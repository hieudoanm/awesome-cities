import AppKit

@MainActor
public enum PixelArtRenderer {
    public static func resizedCopy(of image: NSImage, size: NSSize) -> NSImage {
        let output = NSImage(size: size)
        output.lockFocus()
        NSGraphicsContext.current?.imageInterpolation = .none
        image.draw(
            in: NSRect(origin: .zero, size: size),
            from: .zero,
            operation: .sourceOver,
            fraction: 1
        )
        output.unlockFocus()
        return output
    }
}
