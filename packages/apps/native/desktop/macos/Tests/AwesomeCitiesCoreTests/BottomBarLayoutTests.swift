import AppKit
@testable import AwesomeCitiesCore
import XCTest

/// Regression test for the collapsed-slot bug: the multi-slot rework left slot
/// width unconstrained, so the stack row and every slot laid out zero-width
/// and the transparent bar rendered nothing on screen.
@MainActor
final class BottomBarLayoutTests: XCTestCase {
    private static func city(_ name: String, file: String) -> City {
        City(
            country: "X", capital: name, file: file, environment: "urban",
            continent: "Europe", region: "Western Europe", code: "GB",
            lat: 50, lon: 0
        )
    }

    private func renderAndLayout(_ entries: [CurrentCityBarView.Entry]) -> CurrentCityBarView {
        let view = CurrentCityBarView()
        view.frame = NSRect(x: 0, y: 0, width: 1440, height: BottomBarWindow.barHeight)
        view.render(entries: entries)
        view.layoutSubtreeIfNeeded()
        view.layout()
        return view
    }

    private func entry(_ name: String, _ file: String) -> CurrentCityBarView.Entry {
        CurrentCityBarView.Entry(
            city: Self.city(name, file: file),
            image: NSImage(size: NSSize(width: 180, height: 60)),
            weather: nil
        )
    }

    func testSlotHasFullWidthAndImageFillsIt() {
        let view = renderAndLayout([entry("London", "london.png")])
        guard let row = view.subviews.first as? NSStackView else {
            return XCTFail("missing row")
        }
        // all three slots are always visible — filled or placeholder
        XCTAssertEqual(row.frame.width, 270 * 3 + 28 * 2, accuracy: 1)
        guard let slot = row.arrangedSubviews.first else { return XCTFail("missing slot") }
        XCTAssertEqual(slot.frame.width, 270, accuracy: 1)
        let image = slot.subviews.compactMap { $0 as? NSImageView }.first
        XCTAssertEqual(image?.frame.width ?? 0, 270, accuracy: 1)
        XCTAssertEqual(image?.frame.height ?? 0, 90, accuracy: 1)
        XCTAssertEqual(image?.frame.minY ?? -1, 0, accuracy: 1)
    }

    func testBadgeStaysInsideSlotVertically() {
        let view = renderAndLayout([entry("London", "london.png")])
        guard let row = view.subviews.first as? NSStackView,
              let slot = row.arrangedSubviews.first
        else { return XCTFail("missing slot") }
        let badge = slot.subviews.first {
            !($0 is NSImageView) && !($0 is TrafficLaneView) && !($0 is NSButton)
        }
        XCTAssertNotNil(badge)
        // Slot local coordinates (y up): the badge must not overflow the top.
        XCTAssertLessThanOrEqual(badge!.frame.maxY, slot.frame.height)
        XCTAssertGreaterThanOrEqual(badge!.frame.minY, 82)
    }

    func testThreeSlotsSpreadHorizontally() {
        let view = renderAndLayout([
            entry("London", "london.png"),
            entry("Tokyo", "tokyo.png"),
            entry("Sydney", "sydney.png"),
        ])
        guard let row = view.subviews.first as? NSStackView else {
            return XCTFail("missing row")
        }
        let visible = row.arrangedSubviews.filter { !$0.isHidden }
        XCTAssertEqual(visible.count, 3)
        XCTAssertEqual(row.frame.width, 270 * 3 + 28 * 2, accuracy: 1)
        let xs = visible.map(\.frame.minX)
        XCTAssertEqual(xs, xs.sorted())
        XCTAssertGreaterThan(xs[1], xs[0] + 200)
    }
}
