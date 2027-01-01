import AppKit

/// Single-city content for the persistent transparent bottom bar: the selected
/// skyline at 1.5× size (270×90), bottom-aligned so it touches the Dock, with
/// a pill badge directly above the artwork carrying the city name, the
/// temperature, and the city's local time in its own IANA timezone. The clock
/// ticks on a timer independent of selection or weather updates.
@MainActor
public final class CurrentCityBarView: NSView {
    static let imageSize = NSSize(width: 270, height: 90)
    private static let horizontalPadding: CGFloat = 10
    private static let verticalPadding: CGFloat = 4

    private let imageView = NSImageView()
    private let badgeLabel = NSTextField(labelWithString: "")
    private let badge = NSView()

    private var currentCity: City?
    private var currentWeather: WeatherCondition?
    private var clock: Timer?
    private static var formatters: [String: DateFormatter] = [:]

    public init() {
        super.init(frame: NSRect(x: 0, y: 0, width: 1200, height: BottomBarWindow.barHeight))
        configureImageView()
        configureBadge()
        clock = Timer.scheduledTimer(withTimeInterval: 15, repeats: true) { [weak self] _ in
            Task { @MainActor in self?.updateBadgeText() }
        }
    }

    @available(*, unavailable)
    required init?(coder _: NSCoder) {
        fatalError("init(coder:) is not supported")
    }

    public func render(
        city: City?,
        image: NSImage?,
        weather: WeatherCondition? = nil
    ) {
        currentCity = city
        if weather != nil { currentWeather = weather }
        if city == nil { currentWeather = nil }
        guard let city else {
            imageView.image = nil
            badgeLabel.stringValue = ""
            badge.isHidden = true
            return
        }
        imageView.image = image.map {
            PixelArtRenderer.resizedCopy(of: $0, size: Self.imageSize)
        }
        badge.isHidden = false
        updateBadgeText()
    }

    /// Badge composition, pure for tests: name, temperature, local hh:mm.
    /// 24-hour clock — a bare 12-hour readout without am/pm would be ambiguous.
    static func badgeText(
        city: City,
        weather: WeatherCondition?,
        now: Date = Date()
    ) -> String {
        var text = city.capital
        if let weather {
            text += " · \(weather.temperatureText)"
        }
        let time = timeString(for: city, now: now)
        if !time.isEmpty {
            text += " · \(time)"
        }
        return text
    }

    static func timeString(for city: City, now: Date) -> String {
        guard let identifier = city.timezone,
              let zone = TimeZone(identifier: identifier)
        else { return "" }
        let formatter: DateFormatter
        if let cached = formatters[identifier] {
            formatter = cached
        } else {
            let created = DateFormatter()
            created.dateFormat = "HH:mm"
            created.timeZone = zone
            formatters[identifier] = created
            formatter = created
        }
        return formatter.string(from: now)
    }

    private func updateBadgeText() {
        guard let currentCity else { return }
        badgeLabel.stringValue = Self.badgeText(
            city: currentCity, weather: currentWeather, now: Date()
        )
    }

    private func configureImageView() {
        imageView.imageScaling = .scaleAxesIndependently
        imageView.translatesAutoresizingMaskIntoConstraints = false
        addSubview(imageView)
        NSLayoutConstraint.activate([
            imageView.centerXAnchor.constraint(equalTo: centerXAnchor),
            imageView.bottomAnchor.constraint(equalTo: bottomAnchor),
            imageView.widthAnchor.constraint(equalToConstant: Self.imageSize.width),
            imageView.heightAnchor.constraint(equalToConstant: Self.imageSize.height),
        ])
    }

    private func configureBadge() {
        badge.wantsLayer = true
        badge.layer?.cornerRadius = 10
        badge.layer?.backgroundColor = NSColor.black.withAlphaComponent(0.55).cgColor
        badge.layer?.borderWidth = 0.5
        badge.layer?.borderColor = NSColor.white.withAlphaComponent(0.18).cgColor
        badge.translatesAutoresizingMaskIntoConstraints = false

        badgeLabel.font = .systemFont(ofSize: 11, weight: .semibold)
        badgeLabel.textColor = .white
        badgeLabel.lineBreakMode = .byTruncatingTail
        badgeLabel.maximumNumberOfLines = 1
        badgeLabel.alignment = .center
        badgeLabel.translatesAutoresizingMaskIntoConstraints = false

        badge.addSubview(badgeLabel)
        addSubview(badge)
        NSLayoutConstraint.activate([
            badgeLabel.leadingAnchor.constraint(
                equalTo: badge.leadingAnchor, constant: Self.horizontalPadding
            ),
            badgeLabel.trailingAnchor.constraint(
                equalTo: badge.trailingAnchor, constant: -Self.horizontalPadding
            ),
            badgeLabel.topAnchor.constraint(
                equalTo: badge.topAnchor, constant: Self.verticalPadding
            ),
            badgeLabel.bottomAnchor.constraint(
                equalTo: badge.bottomAnchor, constant: -Self.verticalPadding
            ),
            badge.centerXAnchor.constraint(equalTo: centerXAnchor),
            badge.bottomAnchor.constraint(equalTo: imageView.topAnchor, constant: -3),
        ])
        badge.isHidden = true
    }

    /// Test seams — internal, exercised through @testable import.
    var testCityText: String { badgeLabel.stringValue }
    var testImagePresent: Bool { imageView.image != nil }
    var testBadgeHidden: Bool { badge.isHidden }
}
