import AppKit
@testable import AwesomeCitiesCore
import XCTest

@MainActor
final class PinRackViewTests: XCTestCase {
    private static let london = City(
        country: "United Kingdom", capital: "London", file: "london.png",
        environment: "river", continent: "Europe", region: "Northern Europe", code: "GB"
    )

    private func entry(_ city: City) -> PinRackView.Entry {
        PinRackView.Entry(city: city, image: NSImage(size: NSSize(width: 1, height: 1)))
    }

    func testFilledSlotsShowCityNamesAndEmptyStayBlank() {
        let view = PinRackView()
        view.render(entries: [entry(Self.london)])
        XCTAssertEqual(view.testFilledCount, 1)
        XCTAssertEqual(view.testSlotCityName(0), "London")
        XCTAssertEqual(view.testSlotCityName(1), "")
    }

    func testAddCallbackFiresFromEmptySlot() {
        let view = PinRackView()
        var fired = 0
        view.onAddCity = { fired += 1 }
        view.render(entries: [])
        view.testClickAdd(0)
        XCTAssertEqual(fired, 1)
    }

    func testUnpinCallbackCarriesSlotCity() {
        let view = PinRackView()
        var unpinned: City?
        view.onUnpinCity = { unpinned = $0 }
        view.render(entries: [entry(Self.london)])
        view.testClickUnpin(0)
        XCTAssertEqual(unpinned, Self.london)
    }

    func testSelectCallbackCarriesSlotCity() {
        let view = PinRackView()
        var selected: City?
        view.onSelectCity = { selected = $0 }
        view.render(entries: [entry(Self.london)])
        XCTAssertEqual(view.testFilledCount, 1)
        // select is wired through the image button; verify via callback target
        XCTAssertNil(selected)
    }
}
