import AppKit
@testable import AwesomeCitiesCore
import XCTest

@MainActor
final class TouchBarControllerTests: XCTestCase {
    func testTouchBarDeclaresWeatherThenSelectedCity() {
        let context = makeContext()
        let touchBar = context.controller.makeTouchBar()
        XCTAssertEqual(touchBar.defaultItemIdentifiers, [.weather, .selectedCity, .controlStrip])
    }

    func testWeatherItemRendersConditionAndClears() {
        let context = makeContext()
        let touchBar = context.controller.makeTouchBar()
        let item = context.controller.touchBar(touchBar, makeItemForIdentifier: .weather)
        XCTAssertNotNil(item?.view)
        context.controller.renderWeather(WeatherCondition(temperatureC: 28.4, weatherCode: 2))
        XCTAssertEqual(context.controller.testWeatherText, "28°")
        context.controller.renderWeather(nil)
        XCTAssertEqual(context.controller.testWeatherText, "")
    }

    func testSelectedCityItemShowsOnlyTheCurrentCity() {
        let context = makeContext()
        let touchBar = context.controller.makeTouchBar()
        let item = context.controller.touchBar(touchBar, makeItemForIdentifier: .selectedCity)
        XCTAssertNotNil(item?.view)
        context.controller.render()
        XCTAssertEqual(context.controller.testCityCount, 1)
        XCTAssertEqual(context.controller.testCityLabel(0), "London")

        context.selection.select(index: 2)
        context.controller.render()
        XCTAssertEqual(context.controller.testCityCount, 1)
        XCTAssertEqual(context.controller.testCityLabel(0), "Tokyo")
    }

    func testRenderAcceptsUpToThreeOrderedCities() {
        let context = makeContext()
        _ = context.controller.makeTouchBar()
        context.controller.render(cities: Self.fixtureCities)
        XCTAssertEqual(context.controller.testCityCount, 3)
        XCTAssertEqual(context.controller.testCityLabel(0), "London")
        XCTAssertEqual(context.controller.testCityLabel(1), "Paris")
        XCTAssertEqual(context.controller.testCityLabel(2), "Tokyo")
    }

    func testRenderCapsBeyondThreeCities() {
        let context = makeContext()
        _ = context.controller.makeTouchBar()
        let extra = City(
            country: "X", capital: "Extra", file: "extra.png", environment: "plains"
        )
        context.controller.render(cities: Self.fixtureCities + [extra])
        XCTAssertEqual(context.controller.testCityCount, 3)
    }

    func testUnknownIdentifierReturnsNil() {
        let context = makeContext()
        let touchBar = context.controller.makeTouchBar()
        XCTAssertNil(context.controller.touchBar(
            touchBar,
            makeItemForIdentifier: NSTouchBarItem.Identifier("unknown")
        ))
    }

    func testMakeTouchBarCachesInstance() {
        let context = makeContext()
        XCTAssertTrue(context.controller.makeTouchBar() === context.controller.makeTouchBar())
    }

    private struct Context {
        let selection: CitySelectionController
        let controller: TouchBarController
    }

    func testControlStripItemBuildsCompactly() {
        let context = makeContext()
        let touchBar = context.controller.makeTouchBar()
        let item = context.controller.touchBar(touchBar, makeItemForIdentifier: .controlStrip)
        XCTAssertNotNil(item?.view)
    }

    func testControlStripPinStateToggles() {
        let context = makeContext()
        // pin/unpin must never crash regardless of hardware support; when the
        // runtime API exists the state flag tracks the calls.
        context.controller.pinToControlStrip()
        context.controller.unpinFromControlStrip()
        XCTAssertFalse(context.controller.isPinnedToControlStrip)
    }

    func testControlStripWeatherFlowsToStripLabel() {
        let context = makeContext()
        context.controller.renderWeather(WeatherCondition(temperatureC: 21.2, weatherCode: 1))
        // the strip label mirrors the weather even when unpinned — the item
        // simply never shows anywhere until presented
        XCTAssertEqual(context.controller.testStripText, "21°")
    }

    func testStripShowsUpToThreeCitiesWithBadges() {
        let context = makeContext()
        let three = Array(context.selection.cities.prefix(3))
        context.controller.render(cities: three)
        XCTAssertEqual(context.controller.testStripViewBadges, 3)
        XCTAssertEqual(context.controller.testStripBadge(0), three[0].capital)
    }

    func testStripTrafficLaneIsConfiguredFromCityVehicles() {
        let context = makeContext()
        let three = Array(context.selection.cities.prefix(3))
        context.controller.render(cities: three)
        // the shared lane spans all three slots so vehicles travel across
        XCTAssertGreaterThanOrEqual(context.controller.testStripLaneLength, 540 - 0.5)
    }

    private func makeContext() -> Context {
        let store = CityStore(cities: Self.fixtureCities)
        let defaults = UserDefaults(suiteName: "AwesomeCitiesTouchBarTests.\(UUID().uuidString)")!
        let selection = CitySelectionController(cities: Self.fixtureCities, userDefaults: defaults)
        return Context(
            selection: selection,
            controller: TouchBarController(cityStore: store, selection: selection)
        )
    }

    static let fixtureCities = [
        City(country: "United Kingdom", capital: "London", file: "europe/northern-europe/united-kingdom/london.png", environment: "river", continent: "Europe"),
        City(country: "France", capital: "Paris", file: "paris.png", environment: "river", continent: "Europe"),
        City(country: "Japan", capital: "Tokyo", file: "tokyo.png", environment: "urban", continent: "Asia"),
    ]
}

@MainActor
final class CityStripTests: XCTestCase {
    func testStripUsesVisibleCitiesAndForwardsGlobalSelectionIndex() {
        let (strip, _) = makeStrip()
        var selected: [Int] = []
        strip.onSelectCity = { selected.append($0) }
        strip.render()

        XCTAssertEqual(strip.testVisibleCount, 3)
        XCTAssertEqual(strip.numberOfItems, 3)
        strip.scrubber(strip, didSelectItemAt: 1)
        XCTAssertEqual(selected, [1])
    }

    func testScrubberItemViewUsesCapitalArtworkShape() {
        let (strip, _) = makeStrip()
        strip.render()
        let view = strip.scrubber(strip, viewForItemAt: 0)
        XCTAssertTrue(view is NSScrubberImageItemView)
    }

    func testContinentFilterScopesScrubberItems() {
        let (strip, selection) = makeStrip()
        selection.selectContinent("Europe")
        strip.render()

        XCTAssertEqual(strip.testVisibleCount, 2)
        XCTAssertEqual(strip.numberOfItems, 2)
    }

    private func makeStrip() -> (TouchBarCityStrip, CitySelectionController) {
        let cities = TouchBarControllerTests.fixtureCities
        let store = CityStore(cities: cities)
        let defaults = UserDefaults(suiteName: "AwesomeCitiesStripTests.\(UUID().uuidString)")!
        let selection = CitySelectionController(cities: cities, userDefaults: defaults)
        return (TouchBarCityStrip(cityStore: store, selection: selection), selection)
    }
}
