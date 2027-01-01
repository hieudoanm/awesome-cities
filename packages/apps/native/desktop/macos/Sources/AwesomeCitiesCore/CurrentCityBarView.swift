import AppKit

/// Content for the persistent transparent bottom bar: the pinned city slots in
/// a centered horizontal row, ordered west-to-east by timezone — a small world
/// clock sitting on the Dock. Only filled slots are visible: one pinned city
/// shows one skyline, two show two — no empty placeholder slots padding the
/// row. Each skyline renders at 1.5× size (270×90) bottom-aligned so it
/// touches the Dock. When nothing is pinned at all, a single dashed "+"
/// placeholder keeps the picker discoverable. Filled slots carry a pill badge directly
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
    private let traffic = TrafficLaneView()
    private var clock: Timer?
    private var trafficTimer: Timer?

    public init() {
        super.init(frame: NSRect(x: 0, y: 0, width: 1200, height: BottomBarWindow.barHeight))
        configureRow()
        clock = Timer.scheduledTimer(withTimeInterval: 15, repeats: true) { [weak self] _ in
            Task { @MainActor in self?.tickClocks() }
        }
        trafficTimer = Timer.scheduledTimer(withTimeInterval: 1.0 / 15.0, repeats: true) { [weak self] _ in
            Task { @MainActor in self?.tickTraffic() }
        }
    }

    @available(*, unavailable)
    required init?(coder _: NSCoder) {
        fatalError("init(coder:) is not supported")
    }

    /// Entries arrive already ordered (west-to-east by the pinned ordering).
    /// Only the filled slots stay visible — one or two pins render one or two
    /// skylines with no placeholder padding. The sole exception is the
    /// completely empty bar, which keeps a single "+" slot so the picker
    /// remains discoverable. Hidden slots collapse out of the stack row, so
    /// the strip and its traffic lane shrink to the pinned count.
    public func render(entries: [Entry]) {
        for (index, slot) in slots.enumerated() {
            if entries.indices.contains(index) {
                let entry = entries[index]
                slot.render(city: entry.city, image: entry.image, weather: entry.weather)
                slot.isHidden = false
            } else if entries.isEmpty, index == 0 {
                slot.render(city: nil, image: nil, weather: nil)
                slot.isHidden = false
            } else {
                // clear before hiding so a later shrink doesn't leave stale
                // state in the collapsed slot
                slot.render(city: nil, image: nil, weather: nil)
                slot.isHidden = true
            }
        }
        // vehicles travel the whole strip, so the vocabulary is the union of
        // whatever cities are pinned — boats join when any of them is a
        // water city
        var vehicles: [String] = []
        for entry in entries {
            for name in entry.city.vehicles where !vehicles.contains(name) {
                vehicles.append(name)
            }
        }
        traffic.configure(
            vehicles: vehicles,
            water: entries.contains { $0.city.water },
            length: TrafficLaneView.segmentWidth * Double(max(entries.count, 1))
        )
    }

    /// Invoked when an empty "+" slot is clicked — the app opens the picker.
    public var onAddCity: (() -> Void)?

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

    private func tickTraffic() {
        traffic.step()
    }

    private func configureRow() {
        row.orientation = .horizontal
        row.spacing = 0
        row.alignment = .bottom
        row.translatesAutoresizingMaskIntoConstraints = false
        for slot in slots {
            slot.onAddCity = { [weak self] in self?.onAddCity?() }
            row.addArrangedSubview(slot)
        }
        addSubview(row)
        // the shared traffic lane overlays the whole strip so vehicles drive
        // from one skyline straight into the next; added after the row so it
        // draws above the slot images, and it never intercepts clicks
        traffic.translatesAutoresizingMaskIntoConstraints = false
        addSubview(traffic)
        NSLayoutConstraint.activate([
            row.centerXAnchor.constraint(equalTo: centerXAnchor),
            row.bottomAnchor.constraint(equalTo: bottomAnchor),
            traffic.leadingAnchor.constraint(equalTo: row.leadingAnchor),
            traffic.trailingAnchor.constraint(equalTo: row.trailingAnchor),
            traffic.topAnchor.constraint(equalTo: row.topAnchor, constant: 20),
            traffic.bottomAnchor.constraint(equalTo: row.bottomAnchor),
        ])
    }

    /// Test seams — internal, exercised through @testable import.
    var testCityText: String { slots.first?.testBadgeText ?? "" }
    var testImagePresent: Bool { slots.first?.testImagePresent ?? false }
    var testBadgeHidden: Bool { slots.first?.testBadgeIsHidden ?? true }
    var testFilledSlotCount: Int { slots.filter { $0.testHasCity }.count }
    var testVisibleSlotCount: Int { slots.filter { !$0.isHidden }.count }
    func testSlotText(_ index: Int) -> String { slots[index].testBadgeText }
    var testTrafficLane: TrafficLaneView { traffic }
    func testClickSlotPlaceholder(_ index: Int) { slots[index].testClickPlaceholder() }
}

/// Button that accepts the first click even inside a non-activating panel,
/// so the empty-slot "+" affordance works with a single click.
@MainActor
final class FirstMouseButton: NSButton {
    override func acceptsFirstMouse(for _: NSEvent?) -> Bool { true }
}

/// One skyline-and-badge unit of the bottom bar world clock.
@MainActor
final class CitySlot: NSView {
    private static let horizontalPadding: CGFloat = 10
    private static let verticalPadding: CGFloat = 4

    private let imageView = NSImageView()
    private let badgeLabel = NSTextField(labelWithString: "")
    private let badge = NSView()
    private let placeholder = FirstMouseButton(frame: .zero)
    private var city: City?
    private var weather: WeatherCondition?

    var onAddCity: (() -> Void)?

    override init(frame: NSRect) {
        super.init(frame: frame)
        configureImageView()
        configureBadge()
        configurePlaceholder()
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
            placeholder.isHidden = false
            return
        }
        placeholder.isHidden = true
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
        badge.layer?.backgroundColor = NSColor.black.withAlphaComponent(0.85).cgColor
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

    private func configurePlaceholder() {
        placeholder.title = "+"
        placeholder.isBordered = false
        placeholder.font = .systemFont(ofSize: 30, weight: .ultraLight)
        placeholder.contentTintColor = NSColor.white.withAlphaComponent(0.75)
        placeholder.wantsLayer = true
        placeholder.layer?.cornerRadius = 8
        placeholder.layer?.borderWidth = 1
        placeholder.layer?.borderColor = NSColor.white.withAlphaComponent(0.35).cgColor
        placeholder.target = self
        placeholder.action = #selector(addCityClicked)
        placeholder.translatesAutoresizingMaskIntoConstraints = false
        addSubview(placeholder)
        NSLayoutConstraint.activate([
            placeholder.centerXAnchor.constraint(equalTo: centerXAnchor),
            placeholder.bottomAnchor.constraint(equalTo: bottomAnchor),
            placeholder.widthAnchor.constraint(
                equalToConstant: CurrentCityBarView.imageSize.width
            ),
            placeholder.heightAnchor.constraint(
                equalToConstant: CurrentCityBarView.imageSize.height - 18
            ),
        ])
    }

    @objc private func addCityClicked() {
        onAddCity?()
    }

    var testBadgeText: String { badgeLabel.stringValue }
    var testImagePresent: Bool { imageView.image != nil }
    var testBadgeIsHidden: Bool { badge.isHidden }
    var testHasCity: Bool { city != nil }
    var testPlaceholderHidden: Bool { placeholder.isHidden }
    func testClickPlaceholder() { addCityClicked() }
}
