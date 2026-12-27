import CryptoKit
import Foundation

// Verify with the public key embedded in the shipped client, independently
// of which Sparkle account the publishing machine currently has selected.
guard CommandLine.arguments.count == 4,
      let key = Data(base64Encoded: CommandLine.arguments[1]),
      let signature = Data(base64Encoded: CommandLine.arguments[2]) else {
    exit(1)
}
let archive = try Data(contentsOf: URL(fileURLWithPath: CommandLine.arguments[3]), options: .mappedIfSafe)
let publicKey = try Curve25519.Signing.PublicKey(rawRepresentation: key)
guard publicKey.isValidSignature(signature, for: archive) else {
    fatalError("DMG signature does not match the embedded Sparkle public key")
}
