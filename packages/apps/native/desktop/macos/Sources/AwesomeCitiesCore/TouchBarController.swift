import AppKit

/// The Touch Bar shows only what concerns the current city: a leading weather
/// item and the selected city's skyline with its name. The persistent bottom
/// bar follows the same single-city contract.
@MainActor
public final class TouchBarController: NSObject, NSTouchBarDelegate {
    private var cachedTouchBar: NSTouchBar?
    private let weatherIcon = NSImageView()
    private let weatherLabel = NSTextField(labelWithString: "")
    private let cityImageView = NSImageView()
    private let cityLabel = NSTextField(labelWithString: "")
    private let cityStore: CityStore
    private let selection: CitySelectionController

    public init(cityStore: CityStore, selection: CitySelectionController) {
        self.cityStore = cityStore
        self.selection = selection
        super.init()
    }

    public func makeTouchBar() -> NSTouchBar {
        if let cachedTouchBar { return cachedTouchBar }
        let touchBar = NSTouchBar()
        touchBar.delegate = self
        touchBar.defaultItemIdentifiers = [.weather, .selectedCity]
        cachedTouchBar = touchBar
        render()
        return touchBar
    }

    /// Refresh the weather item. A nil condition collapses it.
    public func renderWeather(_ condition: WeatherCondition?) {
        guard let condition else {
            weatherIcon.image = nil
            weatherLabel.stringValue = ""
            return
        }
        weatherIcon.image = NSImage(
            systemSymbolName: condition.symbolName,
            accessibilityDescription: condition.summary
        )
        weatherLabel.stringValue = condition.temperatureText
    }

    public func touchBar(
        _: NSTouchBar,
        makeItemForIdentifier identifier: NSTouchBarItem.Identifier
    ) -> NSTouchBarItem? {
        if identifier == .weather {
            weatherIcon.imageScaling = .scaleProportionallyDown
            weatherIcon.symbolConfiguration = NSImage.SymbolConfiguration(pointSize: 15, weight: .regular)
            weatherLabel.font = .monospacedDigitSystemFont(ofSize: 13, weight: .medium)
            weatherLabel.textColor = .white
            let stack = NSStackView(views: [weatherIcon, weatherLabel])
            stack.orientation = .horizontal
            stack.spacing = 5
            stack.alignment = .centerY
            stack.edgeInsets = NSEdgeInsets(top: 0, left: 8, bottom: 0, right: 6)
            let item = NSCustomTouchBarItem(identifier: identifier)
            item.view = stack
            return item
        }
        if identifier == .selectedCity {
            cityImageView.imageScaling = .scaleAxesIndependently
            cityImageView.widthAnchor.constraint(equalToConstant: 90).isActive = true
            cityImageView.heightAnchor.constraint(equalToConstant: 30).isActive = true
            cityLabel.font = .systemFont(ofSize: 12, weight: .medium)
            cityLabel.textColor = .white
            cityLabel.lineBreakMode = .byTruncatingTail
            cityLabel.maximumNumberOfLines = 1
            let stack = NSStackView(views: [cityImageView, cityLabel])
            stack.orientation = .horizontal
            stack.spacing = 8
            stack.alignment = .centerY
            stack.edgeInsets = NSEdgeInsets(top: 0, left: 8, bottom: 0, right: 10)
            let item = NSCustomTouchBarItem(identifier: identifier)
            item.view = stack
            return item
        }
        return nil
    }

    /// Re-render the selected-city item from the current selection.
    public func render() {
        guard let city = selection.selectedCity else {
            cityImageView.image = nil
            cityLabel.stringValue = ""
            return
        }
        if let image = cityStore.image(for: city) {
            cityImageView.image = PixelArtRenderer.resizedCopy(
                of: image,
                size: NSSize(width: 90, height: 30)
            )
        } else {
            cityImageView.image = nil
        }
        cityLabel.stringValue = city.capital
    }

    /// Test seams — internal, exercised through @testable import.
    var testWeatherText: String { weatherLabel.stringValue }
    var testCityText: String { cityLabel.stringValue }
    var testCityImagePresent: Bool { cityImageView.image != nil }
}
