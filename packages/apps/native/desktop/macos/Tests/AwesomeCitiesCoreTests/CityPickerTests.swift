import AppKit
@testable import AwesomeCitiesCore
import XCTest

@MainActor
final class CityPickerFilterTests: XCTestCase {
    func testSearchMatchesCapitalCountryAndCode() {
        XCTAssertTrue(CityPickerFilter.matches(Self.london, query: "london"))
        XCTAssertTrue(CityPickerFilter.matches(Self.london, query: "united kingdom"))
        XCTAssertTrue(CityPickerFilter.matches(Self.london, query: "GB"))
    }

    func testSearchRequiresEveryWhitespaceSeparatedTerm() {
        XCTAssertTrue(CityPickerFilter.matches(Self.london, query: "london kingdom"))
        XCTAssertFalse(CityPickerFilter.matches(Self.london, query: "london france"))
    }

    func testSearchIsCaseAndDiacriticInsensitive() {
        let saoPaulo = City(
            country: "Brazil",
            capital: "São Paulo",
            file: "sao-paulo.png",
            environment: "urban",
            continent: "South America",
            code: "BR"
        )
        XCTAssertTrue(CityPickerFilter.matches(saoPaulo, query: "sao paulo"))
        XCTAssertTrue(CityPickerFilter.matches(saoPaulo, query: "SÃO"))
    }

    func testContinentAndQueryNarrowIndices() {
        let cities = [Self.london, Self.paris, Self.tokyo]
        XCTAssertEqual(
            CityPickerFilter.indices(cities: cities, query: "", continent: "Europe"),
            [0, 1]
        )
        XCTAssertEqual(
            CityPickerFilter.indices(cities: cities, query: "paris", continent: "Europe"),
            [1]
        )
        XCTAssertEqual(
            CityPickerFilter.indices(cities: cities, query: "paris", continent: "Asia"),
            []
        )
    }

    func testRegionAndCountryNarrowIndices() {
        let cities = [Self.london, Self.paris, Self.tokyo]
        XCTAssertEqual(
            CityPickerFilter.indices(cities: cities, query: "", continent: nil, region: "Western Europe"),
            [1]
        )
        XCTAssertEqual(
            CityPickerFilter.indices(cities: cities, query: "", continent: nil, country: "Japan"),
            [2]
        )
        XCTAssertEqual(
            CityPickerFilter.indices(cities: cities, query: "", continent: "Europe", region: "Eastern Asia"),
            []
        )
    }

    func testSearchMatchesRegion() {
        XCTAssertTrue(CityPickerFilter.matches(Self.london, query: "northern europe"))
    }

    func testRegionAndCountryOptionListsCascade() {
        let cities = [Self.london, Self.paris, Self.tokyo]
        XCTAssertEqual(
            CityPickerFilter.regions(cities: cities, continent: "Europe"),
            ["Northern Europe", "Western Europe"]
        )
        XCTAssertEqual(
            CityPickerFilter.regions(cities: cities, continent: nil),
            ["Eastern Asia", "Northern Europe", "Western Europe"]
        )
        XCTAssertEqual(
            CityPickerFilter.countries(cities: cities, continent: "Europe", region: "Western Europe"),
            ["France"]
        )
        XCTAssertEqual(
            CityPickerFilter.countries(cities: cities, continent: "Europe", region: nil),
            ["France", "United Kingdom"]
        )
    }

    private static let london = City(
        country: "United Kingdom",
        capital: "London",
        file: "london.png",
        environment: "river",
        continent: "Europe",
        region: "Northern Europe",
        code: "GB",
        timezone: "Europe/London"
    )
    private static let paris = City(
        country: "France",
        capital: "Paris",
        file: "paris.png",
        environment: "river",
        continent: "Europe",
        region: "Western Europe",
        code: "FR"
    )
    private static let tokyo = City(
        country: "Japan",
        capital: "Tokyo",
        file: "tokyo.png",
        environment: "urban",
        continent: "Asia",
        region: "Eastern Asia",
        code: "JP"
    )
}


@MainActor
final class CityPickerWindowControllerTests: XCTestCase {
    func testControllerStartsWithEveryCity() {
        let context = makeContext()
        XCTAssertEqual(context.controller.testFilteredCount, 3)
        XCTAssertEqual(context.controller.testResultText, "3 cities")
    }

    func testControllerAppliesSearchAndSharedContinentFilter() {
        let context = makeContext()
        context.controller.setTestQuery("paris")
        XCTAssertEqual(context.controller.testFilteredCount, 1)

        context.selection.selectContinent("Asia")
        context.controller.reloadData()
        XCTAssertEqual(context.controller.testFilteredCount, 0)

        context.controller.setTestQuery("tokyo")
        XCTAssertEqual(context.controller.testFilteredCount, 1)
    }

    func testControllerAppliesRegionAndCountryFilters() {
        let context = makeContext()
        context.controller.setTestFilters(region: "Western Europe", country: "France")
        XCTAssertEqual(context.controller.testFilteredCount, 1)

        context.controller.setTestFilters(region: "Eastern Asia", country: nil)
        context.selection.selectContinent("Asia")
        context.controller.reloadData()
        XCTAssertEqual(context.controller.testFilteredCount, 1)

        // An invalid region for the continent is reset rather than hiding everything.
        context.selection.selectContinent("Europe")
        context.controller.reloadData()
        XCTAssertEqual(context.controller.testFilteredCount, 2)
    }

    func testMultiCityCountriesCollapseIntoGroupRows() {
        let context = makeGroupedContext()
        // 5 cities but only 4 top-level rows: China collapses into one group.
        XCTAssertEqual(context.controller.testFilteredCount, 5)
        XCTAssertEqual(context.controller.testTopLevelCount, 4)
        XCTAssertFalse(context.controller.testFlatMode)
    }

    func testSearchFlattensGroupsBackToCityRows() {
        let context = makeGroupedContext()
        context.controller.setTestQuery("shanghai")
        XCTAssertTrue(context.controller.testFlatMode)
        XCTAssertEqual(context.controller.testFilteredCount, 1)
        XCTAssertEqual(context.controller.testTopLevelCount, 1)
    }

    func testCountryFilterFlattensGroups() {
        let context = makeGroupedContext()
        context.controller.setTestFilters(region: nil, country: "China")
        XCTAssertTrue(context.controller.testFlatMode)
        XCTAssertEqual(context.controller.testFilteredCount, 2)
    }

    private func makeGroupedContext() -> Context {
        let cities = [
            CityPickerFilterTests.londonFixture,
            City(country: "China", capital: "Beijing", file: "beijing.png", environment: "urban", continent: "Asia", region: "Eastern Asia", code: "CN", isCapital: true),
            City(country: "China", capital: "Shanghai", file: "shanghai.png", environment: "urban", continent: "Asia", region: "Eastern Asia", code: "CN"),
            City(country: "Japan", capital: "Tokyo", file: "tokyo.png", environment: "urban", continent: "Asia", region: "Eastern Asia", code: "JP", isCapital: true),
            City(country: "France", capital: "Paris", file: "paris.png", environment: "river", continent: "Europe", region: "Western Europe", code: "FR", isCapital: true),
        ]
        let store = CityStore(cities: cities)
        let defaults = UserDefaults(suiteName: "AwesomeCitiesPickerTests.\(UUID().uuidString)")!
        let selection = CitySelectionController(cities: cities, userDefaults: defaults)
        return Context(
            selection: selection,
            controller: CityPickerWindowController(cityStore: store, selection: selection)
        )
    }

    private struct Context {
        let selection: CitySelectionController
        let controller: CityPickerWindowController
    }

    private func makeContext() -> Context {
        let cities = [
            CityPickerFilterTests.londonFixture,
            City(country: "France", capital: "Paris", file: "paris.png", environment: "river", continent: "Europe", region: "Western Europe", code: "FR"),
            City(country: "Japan", capital: "Tokyo", file: "tokyo.png", environment: "urban", continent: "Asia", region: "Eastern Asia", code: "JP"),
        ]
        let store = CityStore(cities: cities)
        let defaults = UserDefaults(suiteName: "AwesomeCitiesPickerTests.\(UUID().uuidString)")!
        let selection = CitySelectionController(cities: cities, userDefaults: defaults)
        return Context(
            selection: selection,
            controller: CityPickerWindowController(cityStore: store, selection: selection)
        )
    }
}

@MainActor
final class CurrentCityBarViewTests: XCTestCase {
    func testBarRendersOnlySelectedCityAndClears() {
        let view = CurrentCityBarView()
        let image = NSImage(size: NSSize(width: 1, height: 1))
        view.render(city: CityPickerFilterTests.londonFixture, image: image)

        XCTAssertTrue(view.testCityText.hasPrefix("London · "))
        XCTAssertTrue(view.testImagePresent)
        XCTAssertFalse(view.testBadgeHidden)

        view.render(city: nil, image: nil)
        XCTAssertEqual(view.testCityText, "")
        XCTAssertFalse(view.testImagePresent)
        XCTAssertTrue(view.testBadgeHidden)
    }

    func testBarShowsTemperatureInsteadOfCountry() {
        let view = CurrentCityBarView()
        let image = NSImage(size: NSSize(width: 1, height: 1))
        let weather = WeatherCondition(temperatureC: 18.4, weatherCode: 1)
        view.render(city: CityPickerFilterTests.londonFixture, image: image, weather: weather)
        XCTAssertTrue(view.testCityText.hasPrefix("London · 18° · "))
        XCTAssertFalse(view.testCityText.contains("United Kingdom"))
    }

    func testBadgeTextComposesTimeInCityTimezone() {
        // 2025-01-15 12:30 UTC — London winter is UTC+0, Ho Chi Minh UTC+7
        let now = Date(timeIntervalSince1970: 1_736_944_200)
        let london = CityPickerFilterTests.londonFixture
        let weather = WeatherCondition(temperatureC: 18.4, weatherCode: 1)
        XCTAssertEqual(
            CurrentCityBarView.badgeText(city: london, weather: weather, now: now),
            "London · 18° · 12:30"
        )
        let hcmc = City(
            country: "Vietnam", capital: "Ho Chi Minh City", file: "ho-chi-minh-city.png",
            environment: "river", timezone: "Asia/Ho_Chi_Minh"
        )
        XCTAssertEqual(
            CurrentCityBarView.badgeText(city: hcmc, weather: nil, now: now),
            "Ho Chi Minh City · 19:30"
        )
    }

    func testBarRendersMultipleSlotsInOrder() {
        let view = CurrentCityBarView()
        let image = NSImage(size: NSSize(width: 1, height: 1))
        let cities = [
            City(country: "US", capital: "New York", file: "nyc.png", environment: "urban",
                 timezone: "America/New_York"),
            CityPickerFilterTests.londonFixture,
            City(country: "VN", capital: "Hanoi", file: "hanoi.png", environment: "river",
                 timezone: "Asia/Ho_Chi_Minh"),
        ]
        view.render(
            entries: cities.map {
                CurrentCityBarView.Entry(city: $0, image: image, weather: nil)
            }
        )
        XCTAssertEqual(view.testFilledSlotCount, 3)
        XCTAssertTrue(view.testSlotText(0).hasPrefix("New York · "))
        XCTAssertTrue(view.testSlotText(1).hasPrefix("London · "))
        XCTAssertTrue(view.testSlotText(2).hasPrefix("Hanoi · "))
        // shrinking back to one entry collapses the other slots — only the
        // pinned city shows, no placeholder padding
        view.render(entries: [CurrentCityBarView.Entry(city: cities[0], image: image, weather: nil)])
        XCTAssertEqual(view.testFilledSlotCount, 1)
        XCTAssertEqual(view.testVisibleSlotCount, 1)
    }

    func testPinnedCityShowsNoPlaceholders() {
        let view = CurrentCityBarView()
        let image = NSImage(size: NSSize(width: 1, height: 1))
        view.render(entries: [
            CurrentCityBarView.Entry(city: CityPickerFilterTests.londonFixture, image: image, weather: nil),
        ])
        // one pinned city: exactly one visible slot, no "+" placeholders
        XCTAssertEqual(view.testVisibleSlotCount, 1)
    }

    func testEmptyBarKeepsSinglePlaceholder() {
        let view = CurrentCityBarView()
        view.render(entries: [])
        // nothing pinned at all: a single "+" slot keeps the picker
        // discoverable instead of rendering a void bar
        XCTAssertEqual(view.testVisibleSlotCount, 1)
    }

    func testAddCityCallbackFires() {
        let view = CurrentCityBarView()
        var fired = 0
        view.onAddCity = { fired += 1 }
        view.render(entries: [])
        view.testClickSlotPlaceholder(0)
        XCTAssertEqual(fired, 1)
    }

    func testBadgeTextOmitsTimeWhenTimezoneUnknown() {
        let city = City(
            country: "X", capital: "Nowhere", file: "nowhere.png", environment: "plains"
        )
        XCTAssertEqual(
            CurrentCityBarView.badgeText(city: city, weather: nil, now: Date()),
            "Nowhere"
        )
    }
}

private extension CityPickerFilterTests {
    static var londonFixture: City { london }
}
