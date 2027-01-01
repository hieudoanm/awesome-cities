import AppKit
@testable import AwesomeCitiesCore
import XCTest

@MainActor
final class PixelArtRendererTests: XCTestCase {
    func testResizedCopyUsesRequestedDimensions() {
        let image = NSImage(size: NSSize(width: 4, height: 2))
        image.lockFocus()
        NSColor.red.setFill()
        NSRect(x: 0, y: 0, width: 4, height: 2).fill()
        image.unlockFocus()

        let resized = PixelArtRenderer.resizedCopy(
            of: image,
            size: NSSize(width: 90, height: 30)
        )
        XCTAssertEqual(resized.size, NSSize(width: 90, height: 30))
        XCTAssertNotNil(resized.tiffRepresentation)
    }
}
