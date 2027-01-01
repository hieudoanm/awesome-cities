import AppKit

/// One menu-bar dropdown row for the world clock: the city name flush left,
/// its local time and temperature flush right, all in a single line. Rows are
/// installed as custom-view menu items — AppKit menus have no native
/// trailing-alignment, so alignment lives in Auto Layout here.
@MainActor
public final class CityMenuRowView: NSView {
    public static let rowWidth: CGFloat = 280
    public static let rowHeight: CGFloat = 24

    private let nameLabel = NSTextField(labelWithString: "")
    private let detailLabel = NSTextField(labelWithString: "")

    public private(set) var city: City?
    private var weather: WeatherCondition?

    public init(city: City, weather: WeatherCondition?) {
        super.init(frame: NSRect(x: 0, y: 0, width: Self.rowWidth, height: Self.rowHeight))
        self.city = city
        self.weather = weather
        configureLabels()
        refresh()
    }

    @available(*, unavailable)
    required init?(coder _: NSCoder) {
        fatalError("init(coder:) is not supported")
    }

    public func update(weather: WeatherCondition?) {
        self.weather = weather
        refresh()
    }

    /// Re-render the row — cheap enough to run on every menu opening, which
    /// keeps the clock honest without a dedicated timer.
    public func refresh(now: Date = Date()) {
        guard let city else { return }
        nameLabel.stringValue = city.capital
        detailLabel.stringValue = Self.detailText(city: city, weather: weather, now: now)
    }

    /// Right-hand side composition, pure for tests: "14:30 · 18°" — time
    /// first, then temperature, in the city's own timezone. Pieces that are
    /// unknown simply drop out rather than leaving dangling separators.
    static func detailText(city: City, weather: WeatherCondition?, now: Date) -> String {
        var parts: [String] = []
        let time = CurrentCityBarView.timeString(for: city, now: now)
        if !time.isEmpty { parts.append(time) }
        if let weather { parts.append(weather.temperatureText) }
        return parts.joined(separator: " · ")
    }

    private func configureLabels() {
        nameLabel.font = .systemFont(ofSize: 13, weight: .medium)
        nameLabel.lineBreakMode = .byTruncatingTail
        nameLabel.maximumNumberOfLines = 1
        detailLabel.font = .monospacedDigitSystemFont(ofSize: 13, weight: .regular)
        detailLabel.alignment = .right
        detailLabel.lineBreakMode = .byClipping

        for label in [nameLabel, detailLabel] {
            label.translatesAutoresizingMaskIntoConstraints = false
            addSubview(label)
        }
        detailLabel.setContentCompressionResistancePriority(.required, for: .horizontal)
        nameLabel.setContentCompressionResistancePriority(.defaultLow, for: .horizontal)
        NSLayoutConstraint.activate([
            nameLabel.leadingAnchor.constraint(equalTo: leadingAnchor, constant: 20),
            nameLabel.centerYAnchor.constraint(equalTo: centerYAnchor),
            detailLabel.leadingAnchor.constraint(
                greaterThanOrEqualTo: nameLabel.trailingAnchor, constant: 12
            ),
            detailLabel.trailingAnchor.constraint(equalTo: trailingAnchor, constant: -20),
            detailLabel.centerYAnchor.constraint(equalTo: centerYAnchor),
        ])
    }

    /// Test seams — internal, exercised through @testable import.
    var testNameText: String { nameLabel.stringValue }
    var testDetailText: String { detailLabel.stringValue }
}
