import AppKit
@testable import AwesomeCitiesCore
import XCTest

@MainActor
final class TouchBarWindowTests: XCTestCase {
    func testWindowDelegatesTouchBarCreationToProvider() {
        let store = CityStore(cities: [
            City(country: "France", capital: "Paris", file: "paris.png", environment: "river"),
        ])
        let defaults = UserDefaults(suiteName: "AwesomeCitiesWindowTests.\(UUID().uuidString)")!
        let selection = CitySelectionController(cities: store.cities, userDefaults: defaults)
        let controller = TouchBarController(cityStore: store, selection: selection)
        let window = TouchBarWindow(
            contentRect: NSRect(x: 0, y: 0, width: 100, height: 100),
            styleMask: [.titled],
            backing: .buffered,
            defer: false
        )
        window.touchBarProvider = controller
        XCTAssertTrue(window.makeTouchBar() === controller.makeTouchBar())
    }
}
