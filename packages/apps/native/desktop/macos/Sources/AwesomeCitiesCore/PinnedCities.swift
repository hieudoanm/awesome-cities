import Foundation

/// The user's pinned cities — at most three, shown together in the Touch Bar
/// and the bottom bar as a small world clock. Pins persist in UserDefaults and
/// are always presented ordered by timezone: ascending current UTC offset
/// (west to east), so the row reads the way the sun moves. Cities without a
/// known IANA zone sort last in stable order.
@MainActor
public final class PinnedCities {
    public static let maxCount = 3
    public static let defaultDefaultsKey = "awesome-cities.pinned-city-files"

    public private(set) var files: [String]
    public var onChange: (() -> Void)?

    private let userDefaults: UserDefaults
    private let defaultsKey: String

    public init(
        userDefaults: UserDefaults = .standard,
        defaultsKey: String = PinnedCities.defaultDefaultsKey
    ) {
        self.userDefaults = userDefaults
        self.defaultsKey = defaultsKey
        files = userDefaults.stringArray(forKey: defaultsKey) ?? []
    }

    public func isPinned(_ city: City) -> Bool {
        files.contains(city.file)
    }

    public var isFull: Bool { files.count >= Self.maxCount }

    /// Flip the pin state. Adding beyond the capacity is a no-op that reports
    /// the city is still unpinned — the caller surfaces nothing, the row
    /// simply does not change.
    @discardableResult
    public func toggle(_ city: City) -> Bool {
        if let position = files.firstIndex(of: city.file) {
            files.remove(at: position)
        } else {
            guard files.count < Self.maxCount else { return false }
            files.append(city.file)
        }
        userDefaults.set(files, forKey: defaultsKey)
        onChange?()
        return files.contains(city.file)
    }

    /// Pins resolved against the corpus and ordered west-to-east by current
    /// UTC offset. Unknown or missing cities drop out silently.
    public func orderedCities(from all: [City], at date: Date = Date()) -> [City] {
        let pinned = files.compactMap { file in all.first { $0.file == file } }
        return Self.timezoneOrdered(pinned, at: date)
    }

    /// West-to-east ordering: ascending current UTC offset — DST-aware because
    /// it reads the zone's offset at the given instant, not a fixed value.
    /// Ties break by city name; unknown zones sink to the end, stable.
    public static func timezoneOrdered(_ cities: [City], at date: Date = Date()) -> [City] {
        cities
            .enumerated()
            .sorted { lhs, rhs in
                let l = utcOffsetMinutes(lhs.element, at: date)
                let r = utcOffsetMinutes(rhs.element, at: date)
                if l != r { return l < r }
                if l == Int.max { return lhs.offset < rhs.offset }
                let byName = lhs.element.capital.localizedCompare(rhs.element.capital)
                if byName != .orderedSame { return byName == .orderedAscending }
                return lhs.offset < rhs.offset
            }
            .map(\.element)
    }

    /// Minutes east of UTC right now; `Int.max` when the zone is unknown so
    /// those cities sort after every real zone.
    public static func utcOffsetMinutes(_ city: City, at date: Date = Date()) -> Int {
        guard let identifier = city.timezone,
              let zone = TimeZone(identifier: identifier)
        else { return Int.max }
        return zone.secondsFromGMT(for: date) / 60
    }
}
