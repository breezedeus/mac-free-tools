"""Publish signed FrameMemo or FramePDF DMGs from a local signing Mac."""
import argparse
import hashlib
import json
from pathlib import Path
import plistlib
import re
import subprocess
import tempfile
import xml.etree.ElementTree as ET

REPO = "breezedeus/mac-free-tools"
ROOT = Path(__file__).resolve().parents[1]
NS = "http://www.andymatuschak.org/xml-namespaces/sparkle"
ET.register_namespace("sparkle", NS)
BUNDLE = {"FrameMemo": "com.framememo.mac", "FramePDF": "com.breezedeus.FramePDF"}
KEYS = {
    "framememo": "Qc2LoKuMNf8o0YHOTxV//vfZOHTVaYShB4MmvgYPb2U=",
    "framememo-preview": "WdZKAlkbolMJOb44uXbKWxTzQdMQyYRlYwuIctlxQyU=",
    "framepdf": "vWZdYxkwEJ4JvAWv0tOJFp1U79fSwL0x4fFNmEXcqkY=",
}


def run(*args, cwd=ROOT):
    return subprocess.run(args, cwd=cwd, check=True, stdout=subprocess.PIPE, text=True).stdout.strip()


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def inspect(image, mount, name, channel):
    run("hdiutil", "attach", "-readonly", "-nobrowse", "-quiet", "-mountpoint", mount, image)
    try:
        app = mount / (name + ".app")
        requirement = (f'=anchor apple generic and identifier "{BUNDLE[name]}" and '
                       'certificate leaf[subject.OU] = "AKZN2MJP5C" and '
                       'certificate leaf[field.1.2.840.113635.100.6.1.13] exists')
        run("codesign", "--verify", "--deep", "--strict", "--all-architectures", "-R", requirement, app)
        require({"arm64", "x86_64"} <= set(run("lipo", "-archs", app / "Contents/MacOS" / name).split()),
                "Expected a universal app")
        info = plistlib.loads((app / "Contents/Info.plist").read_bytes())
        expected = f"https://raw.githubusercontent.com/{REPO}/main/appcast/{channel}.xml"
        require(info["SUFeedURL"] == expected and info["SUPublicEDKey"] == KEYS[channel],
                "Unexpected update channel or public key")
        if name == "FrameMemo":
            require(info["FrameMemoDiagnosticsEnabled"] == channel.endswith("-preview"), "Wrong variant")
        return info
    finally:
        run("hdiutil", "detach", "-quiet", mount)


def make_feed(path, name, channel, signer, image, info, url, page):
    version = info["CFBundleShortVersionString"]
    build = info["CFBundleVersion"]
    old = ET.parse(ROOT / "appcast" / path.name).find("channel/item")
    if old is not None:
        old_version = old.findtext(f"{{{NS}}}shortVersionString")
        old_build = old.findtext(f"{{{NS}}}version")
        if version == old_version:
            require(build == old_build, "Cannot reuse an existing version with a different build")
        else:
            def parts(value):
                return tuple(map(int, value.split(".")))
            require(parts(version) > parts(old_version) and parts(build) > parts(old_build),
                    "Increase both the marketing version and build number")
    account = BUNDLE[name] + (".preview" if channel.endswith("-preview") else "")
    sign = [signer, "--account", account]
    signature = run(*sign, "-p", image)
    run("swift", ROOT / "scripts/verify-update.swift", KEYS[channel], signature, image)
    rss = ET.Element("rss", version="2.0")
    feed = ET.SubElement(rss, "channel")
    title = name + (" Preview" if channel.endswith("-preview") else "")
    ET.SubElement(feed, "title").text = title
    ET.SubElement(feed, f"{{{NS}}}bundleIdentifier").text = BUNDLE[name]
    item = ET.SubElement(feed, "item")
    ET.SubElement(item, "title").text = f"{title} {version}"
    ET.SubElement(item, "link").text = page
    for key, value in [("version", build), ("shortVersionString", version),
                       ("minimumSystemVersion", info["LSMinimumSystemVersion"])]:
        ET.SubElement(item, f"{{{NS}}}{key}").text = value
    ET.SubElement(item, "enclosure", {"url": url, "length": str(image.stat().st_size),
                                     "type": "application/octet-stream", f"{{{NS}}}edSignature": signature})
    ET.ElementTree(rss).write(path, encoding="utf-8", xml_declaration=True)
    run(*sign, path)
    run(*sign, "--verify", path)


def update_readme(name, version, url, page):
    label = "memo" if name == "FrameMemo" else "pdf"
    suffix = " Preview" if label == "memo" else ""
    text = (ROOT / "README.md").read_text()
    for pattern, replacement in [
        (rf"\[v[\d.]+{suffix} · DMG\]\[{label}\]", f"[v{version}{suffix} · DMG][{label}]"),
        (rf"^\[{label}\]: .*", f"[{label}]: {url}"),
        (rf"^\[{label}-notes\]: .*", f"[{label}-notes]: {page}"),
    ]:
        text, count = re.subn(pattern, replacement, text, flags=re.MULTILINE)
        require(count == 1, "Unexpected download table format")
    if label == "memo":
        return text.replace("帧记 Preview 版使用临时签名，未经 Apple 公证", "帧记 Preview 版使用 Developer ID 签名").replace(
            "FrameMemo Preview is ad hoc signed, is not notarized and", "FrameMemo Preview is signed with Developer ID and")
    return text.replace("帧阅 v0.8.2.1 使用临时签名，未经 Apple 公证。", "帧阅使用 Developer ID 签名。").replace(
        "FramePDF v0.8.2.1 is ad hoc signed and has not been notarized by Apple.", "FramePDF is signed with Developer ID.")


def publish(args, work):
    name, version = args.app, args.version
    require(re.fullmatch(r"[0-9]+(?:\.[0-9]+){2,3}", version), "Invalid version")
    if args.publish:
        require(run("git", "branch", "--show-current") == "main" and not run("git", "status", "--porcelain"),
                "Use a clean mac-free-tools main checkout")
        require(re.sub(r"\.git$", "", run("git", "remote", "get-url", "origin")) == f"https://github.com/{REPO}",
                "Unexpected origin")
        run("git", "pull", "--ff-only")
    tag = f"{name.lower()}-v{version}"
    page = f"https://github.com/{REPO}/releases/tag/{tag}"
    variants = [("", f"FramePDF-v{version}-macOS")] if name == "FramePDF" else [
        (suffix, f"FrameMemo-{version}-universal{suffix}") for suffix in ("", "-preview")]
    files, feeds, links = [], [], []
    for suffix, stem in variants:
        image = args.directory / (stem + ".dmg")
        checksum = args.directory / (image.name + ".sha256")
        require(checksum.read_text().split() == [hashlib.sha256(image.read_bytes()).hexdigest(), image.name],
                f"Checksum mismatch for {image.name}")
        channel = name.lower() + suffix
        info = inspect(image, work / "mount", name, channel)
        require(info["CFBundleShortVersionString"] == version, "Wrong DMG version")
        url = f"https://github.com/{REPO}/releases/download/{tag}/{image.name}"
        feed = work / (channel + ".xml")
        make_feed(feed, name, channel, args.signer, image, info, url, page)
        feeds.append(feed)
        files.extend([image, checksum])
        label = "Preview" if suffix else name
        links.append(f"[下载 · Download {label} DMG]({url}) · [SHA-256]({url}.sha256)")
    readme = update_readme(name, version, url, page)
    print("Verified", *feeds)
    if not args.publish:
        return
    notes = work / "release.md"
    notes.write_text("\n\n".join(links) + "\n\n" + args.notes.read_text())
    releases = json.loads(run("gh", "api", "--paginate", "--slurp", f"repos/{REPO}/releases?per_page=100"))
    if not any(r["tag_name"] == tag for batch in releases for r in batch):
        title = "帧记 FrameMemo" if name == "FrameMemo" else "帧阅 FramePDF"
        run("gh", "release", "create", tag, "-R", REPO, "--target", "main", "--title", f"{title} v{version}",
            "--notes-file", notes, *files)
    release = json.loads(run("gh", "api", f"repos/{REPO}/releases/tags/{tag}"))
    require(not release["draft"] and not release["prerelease"], "Expected stable release")
    assets = {a["name"]: a for a in release["assets"]}
    for file in files:
        require(assets[file.name]["digest"] == "sha256:" + hashlib.sha256(file.read_bytes()).hexdigest(),
                f"Remote asset mismatch for {file.name}")
    for feed in feeds:
        (ROOT / "appcast" / feed.name).write_bytes(feed.read_bytes())
    (ROOT / "README.md").write_text(readme)
    if run("git", "status", "--porcelain"):
        run("git", "commit", "-m", f"Publish {name} {version}", "--", "README.md",
            *["appcast/" + feed.name for feed in feeds])
    run("git", "push", "origin", "HEAD:main")
    print(page)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("app", choices=BUNDLE)
    parser.add_argument("version")
    parser.add_argument("directory", type=Path)
    parser.add_argument("signer", type=Path)
    parser.add_argument("notes", type=Path)
    parser.add_argument("--publish", action="store_true")
    options = parser.parse_args()
    options.directory = options.directory.resolve()
    options.signer = options.signer.resolve()
    with tempfile.TemporaryDirectory() as tmp:
        publish(options, Path(tmp))
