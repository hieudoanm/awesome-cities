import AppKit

/// Loads the standalone vehicle sprite PNGs exported from the art pipeline
/// (packages/assets/arts/sprites/props/vehicles). The app bundle carries a copy
/// under Resources/sprites/vehicles; the source-tree fallback keeps `swift run`
/// and tests working before bundling.
@MainActor
public enum VehicleSprites {
    private static var cache: [String: NSImage?] = [:]

    public static func image(named name: String) -> NSImage? {
        if let cached = cache[name] {
            return cached
        }
        let loaded = NSImage(contentsOf: spriteURL(named: name))
        cache[name] = loaded
        return loaded
    }

    /// Sprites are authored facing right; traffic travelling right-to-left
    /// draws a mirrored copy. Flips are cached alongside the originals.
    public static func image(named name: String, facingLeft: Bool) -> NSImage? {
        guard facingLeft else { return image(named: name) }
        let key = "\(name)#flipped"
        if let cached = cache[key] {
            return cached
        }
        guard let original = image(named: name) else {
            cache[key] = nil
            return nil
        }
        let flipped = flippedCopy(of: original)
        cache[key] = flipped
        return flipped
    }

    static func flippedCopy(of image: NSImage) -> NSImage {
        let size = image.size
        let output = NSImage(size: size)
        output.lockFocus()
        NSGraphicsContext.current?.imageInterpolation = .none
        let transform = NSAffineTransform()
        transform.translateX(by: size.width, yBy: 0)
        transform.scaleX(by: -1, yBy: 1)
        transform.concat()
        image.draw(
            in: NSRect(origin: .zero, size: size),
            from: .zero,
            operation: .sourceOver,
            fraction: 1
        )
        output.unlockFocus()
        return output
    }

    static func spriteURL(named name: String) -> URL {
        vehiclesDirectory().appendingPathComponent("\(name).png")
    }

    static func vehiclesDirectory(fileManager: FileManager = .default) -> URL {
        if let bundled = Bundle.main.resourceURL?
            .appendingPathComponent("sprites", isDirectory: true)
            .appendingPathComponent("vehicles", isDirectory: true),
           fileManager.fileExists(atPath: bundled.path)
        {
            return bundled
        }
        // Sources/AwesomeCitiesCore/VehicleSprites.swift → macos; four more
        // levels up is packages/, matching CityStore.sourcePackagesURL.
        var packagesURL = URL(fileURLWithPath: #filePath)
            .deletingLastPathComponent()
            .deletingLastPathComponent()
            .deletingLastPathComponent()
        for _ in 0 ..< 4 {
            packagesURL.deleteLastPathComponent()
        }
        return packagesURL
            .appendingPathComponent("assets", isDirectory: true)
            .appendingPathComponent("arts", isDirectory: true)
            .appendingPathComponent("sprites", isDirectory: true)
            .appendingPathComponent("props", isDirectory: true)
            .appendingPathComponent("vehicles", isDirectory: true)
            .standardizedFileURL
    }

    /// Test seam — drop cached images so a changed sprite directory reloads.
    static func resetCache() {
        cache = [:]
    }
}
