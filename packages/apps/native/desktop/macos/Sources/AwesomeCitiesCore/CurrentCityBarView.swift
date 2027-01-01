import AppKit

/// Content for the persistent transparent bottom bar: up to three city slots
/// in a centered horizontal row, ordered west-to-east by timezone — a small
/// world clock sitting on the Dock. Each slot is the skyline at 1.5× size
/// (270×90) bottom-aligned so it touches the Dock, with a pill badge directly
/// above — overlapping the artwork's transparent sky slightly so it never
/// clips the window edge — carrying the city name, the temperature, and the
/// city's local time
/// in its own IANA timezone. The clocks tick on a timer independent of
/// selection or weather updates.
@MainActor
public final class CurrentCityBarView: NSView {
    static let imageSize = NSSize(width: 270, height: 90)

    public struct Entry {
        public let city: City
        public let image: NSImage?
        public let weather: WeatherCondition?

        public init(city: City, image: NSImage?, weather: WeatherCondition?) {
            self.city = city
            self.image = image
            self.weather = weather
        }
    }

    private let row = NSStackView()
    private let slots = (0 ..< PinnedCities.maxCount).map { _ in CitySlot() }
    private var clock: Timer?

    public init() {
        super.init(frame: NSRect(x: 0, y: 0, width: 1200, height: BottomBarWindow.barHeight))
        configureRow()
        clock = Timer.scheduledTimer(withTimeInterval: 15, repeats: true) { [weak self] _ in
            Task { @MainActor in self?.tickClocks() }
        }
    }

    @available(*, unavailable)
    required init?(coder _: NSCoder) {
        fatalError("init(coder:) is not supported")
    }

    /// Entries arrive already ordered (west-to-east by the pinned ordering).
    public func render(entries: [Entry]) {
        for (index, slot) in slots.enumerated() {
            if entries.indices.contains(index) {
                let entry = entries[index]
                slot.render(city: entry.city, image: entry.image, weather: entry.weather)
                slot.isHidden = false
            } else {
                slot.render(city: nil, image: nil, weather: nil)
                slot.isHidden = true
            }
        }
    }

    /// Single-city convenience — the unpinned fallback presentation.
    public func render(city: City?, image: NSImage?, weather: WeatherCondition? = nil) {
        if let city {
            render(entries: [Entry(city: city, image: image, weather: weather)])
        } else {
            render(entries: [])
        }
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

    private static var formatters: [String: DateFormatter] = [:]

    private func tickClocks() {
        for slot in slots where !slot.isHidden {
            slot.updateClock()
        }
    }

    private func configureRow() {
        row.orientation = .horizontal
        row.spacing = 28
        row.alignment = .bottom
        row.translatesAutoresizingMaskIntoConstraints = false
        for slot in slots {
            row.addArrangedSubview(slot)
        }
        addSubview(row)
        NSLayoutConstraint.activate([
            row.centerXAnchor.constraint(equalTo: centerXAnchor),
            row.bottomAnchor.constraint(equalTo: bottomAnchor),
        ])
    }

    /// Test seams — internal, exercised through @testable import.
    var testCityText: String { slots.first?.testBadgeText ?? "" }
    var testImagePresent: Bool { slots.first?.testImagePresent ?? false }
    var testBadgeHidden: Bool { slots.first?.testBadgeIsHidden ?? true }
    var testVisibleSlotCount: Int { slots.filter { !$0.isHidden }.count }
    func testSlotText(_ index: Int) -> String { slots[index].testBadgeText }
}

/// One skyline-and-badge unit of the bottom bar world clock.
@MainActor
final class CitySlot: NSView {
    private static let horizontalPadding: CGFloat = 10
    private static let verticalPadding: CGFloat = 4

    private let imageView = NSImageView()
    private let badgeLabel = NSTextField(labelWithString: "")
    private let badge = NSView()
    private var city: City?
    private var weather: WeatherCondition?

    override init(frame: NSRect) {
        super.init(frame: frame)
        configureImageView()
        configureBadge()
    }

    @available(*, unavailable)
    required init?(coder _: NSCoder) {
        fatalError("init(coder:) is not supported")
    }

    func render(city: City?, image: NSImage?, weather: WeatherCondition?) {
        self.city = city
        self.weather = weather
        guard let city else {
            imageView.image = nil
            badgeLabel.stringValue = ""
            badge.isHidden = true
            return
        }
        imageView.image = image.map {
            PixelArtRenderer.resizedCopy(of: $0, size: CurrentCityBarView.imageSize)
        }
        badge.isHidden = false
        badgeLabel.stringValue = CurrentCityBarView.badgeText(
            city: city, weather: weather, now: Date()
        )
    }

    func updateClock() {
        guard let city else { return }
        badgeLabel.stringValue = CurrentCityBarView.badgeText(
            city: city, weather: weather, now: Date()
        )
    }

    private func configureImageView() {
        imageView.imageScaling = .scaleAxesIndependently
        imageView.translatesAutoresizingMaskIntoConstraints = false
        addSubview(imageView)
        NSLayoutConstraint.activate([
            imageView.leadingAnchor.constraint(equalTo: leadingAnchor),
            imageView.trailingAnchor.constraint(equalTo: trailingAnchor),
            imageView.bottomAnchor.constraint(equalTo: bottomAnchor),
            imageView.widthAnchor.constraint(
                equalToConstant: CurrentCityBarView.imageSize.width
            ),
            imageView.heightAnchor.constraint(
                equalToConstant: CurrentCityBarView.imageSize.height
            ),
            imageView.topAnchor.constraint(equalTo: topAnchor, constant: 20),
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
            badge.bottomAnchor.constraint(equalTo: imageView.topAnchor, constant: 7),
        ])
        badge.isHidden = true
    }

    var testBadgeText: String { badgeLabel.stringValue }
    var testImagePresent: Bool { imageView.image != nil }
    var testBadgeIsHidden: Bool { badge.isHidden }
}
