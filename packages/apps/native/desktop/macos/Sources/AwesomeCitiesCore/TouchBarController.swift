import AppKit

@MainActor
public final class TouchBarController: NSObject, NSTouchBarDelegate {
    public var onSelectCity: ((Int) -> Void)? {
        get { cityStrip.onSelectCity }
        set { cityStrip.onSelectCity = newValue }
    }

    private var cachedTouchBar: NSTouchBar?
    private let cityStrip: TouchBarCityStrip
    private let weatherIcon = NSImageView()
    private let weatherLabel = NSTextField(labelWithString: "")

    public init(cityStore: CityStore, selection: CitySelectionController) {
        cityStrip = TouchBarCityStrip(cityStore: cityStore, selection: selection)
        super.init()
    }

    /// Refresh the weather item shown at the leading edge of the Touch Bar.
    /// A nil condition collapses the item so the strip keeps the full width.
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

    public func makeTouchBar() -> NSTouchBar {
        if let cachedTouchBar { return cachedTouchBar }
        let touchBar = NSTouchBar()
        touchBar.delegate = self
        touchBar.defaultItemIdentifiers = [.weather, .cityStrip]
        cachedTouchBar = touchBar
        render()
        return touchBar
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
        guard identifier == .cityStrip else { return nil }
        let item = NSCustomTouchBarItem(identifier: identifier)
        item.view = cityStrip
        return item
    }

    public func render() {
        cityStrip.render()
    }

    /// Test seam — internal, exercised through @testable import.
    var testCityStrip: TouchBarCityStrip { cityStrip }
}
