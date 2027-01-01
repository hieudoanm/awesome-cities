import AppKit
@testable import AwesomeCitiesCore
import XCTest

@MainActor
final class TouchBarControllerTests: XCTestCase {
    func testTouchBarDeclaresWeatherThenCityStrip() {
        let context = makeContext()
        let touchBar = context.controller.makeTouchBar()
        XCTAssertEqual(touchBar.defaultItemIdentifiers, [.weather, .cityStrip])
    }

    func testWeatherItemRendersConditionAndClears() {
        let context = makeContext()
        let touchBar = context.controller.makeTouchBar()
        let item = context.controller.touchBar(touchBar, makeItemForIdentifier: .weather)
        XCTAssertNotNil(item?.view)
        context.controller.renderWeather(WeatherCondition(temperatureC: 28.4, weatherCode: 2))
        context.controller.renderWeather(nil)
        // Nil collapses the item without throwing — the strip keeps full width.
    }

    func testCityItemUsesSharedStripAndUnknownIdentifierReturnsNil() {
        let context = makeContext()
        let touchBar = context.controller.makeTouchBar()
        let item = context.controller.touchBar(touchBar, makeItemForIdentifier: .cityStrip)
        XCTAssertTrue(item?.view === context.controller.testCityStrip)
        XCTAssertNil(context.controller.touchBar(
            touchBar,
            makeItemForIdentifier: NSTouchBarItem.Identifier("unknown")
        ))
    }

    func testStripUsesVisibleCitiesAndForwardsGlobalSelectionIndex() {
        let context = makeContext()
        var selected: [Int] = []
        context.controller.onSelectCity = { selected.append($0) }
        context.controller.render()

        XCTAssertEqual(context.controller.testCityStrip.testVisibleCount, 3)
        XCTAssertEqual(context.controller.testCityStrip.numberOfItems, 3)
        context.controller.testCityStrip.scrubber(
            context.controller.testCityStrip,
            didSelectItemAt: 1
        )
        XCTAssertEqual(selected, [1])
    }


    func testScrubberItemViewUsesCapitalArtworkShape() {
        let context = makeContext()
        context.controller.render()
        let view = context.controller.testCityStrip.scrubber(
            context.controller.testCityStrip,
            viewForItemAt: 0
        )
        XCTAssertTrue(view is NSScrubberImageItemView)
    }

    func testContinentFilterScopesScrubberItems() {
        let context = makeContext()
        context.selection.selectContinent("Europe")
        context.controller.render()

        XCTAssertEqual(context.controller.testCityStrip.testVisibleCount, 2)
        XCTAssertEqual(context.controller.testCityStrip.numberOfItems, 2)
    }

    func testMakeTouchBarCachesInstance() {
        let context = makeContext()
        XCTAssertTrue(context.controller.makeTouchBar() === context.controller.makeTouchBar())
    }

    private struct Context {
        let selection: CitySelectionController
        let controller: TouchBarController
    }

    private func makeContext() -> Context {
        let cities = [
            City(country: "United Kingdom", capital: "London", file: "london.png", environment: "river", continent: "Europe"),
            City(country: "France", capital: "Paris", file: "paris.png", environment: "river", continent: "Europe"),
            City(country: "Japan", capital: "Tokyo", file: "tokyo.png", environment: "urban", continent: "Asia"),
        ]
        let store = CityStore(cities: cities)
        let defaults = UserDefaults(suiteName: "AwesomeCitiesTouchBarTests.\(UUID().uuidString)")!
        let selection = CitySelectionController(cities: cities, userDefaults: defaults)
        return Context(
            selection: selection,
            controller: TouchBarController(cityStore: store, selection: selection)
        )
    }
}
