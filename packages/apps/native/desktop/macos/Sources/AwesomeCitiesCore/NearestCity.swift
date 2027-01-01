import Foundation

/// Pure nearest-city geometry. No CoreLocation import — coordinates arrive as
/// plain doubles so the logic stays unit-testable off-device.
public enum NearestCity {
    /// Great-circle distance in kilometres (mean Earth radius).
    public static func haversineKm(
        lat1: Double,
        lon1: Double,
        lat2: Double,
        lon2: Double
    ) -> Double {
        let radiusKm = 6371.0
        let dLat = (lat2 - lat1) * .pi / 180
        let dLon = (lon2 - lon1) * .pi / 180
        let a = sin(dLat / 2) * sin(dLat / 2)
            + cos(lat1 * .pi / 180) * cos(lat2 * .pi / 180) * sin(dLon / 2) * sin(dLon / 2)
        return radiusKm * 2 * atan2(sqrt(a), sqrt(1 - a))
    }

    /// The closest city with known coordinates, or nil when nothing in the
    /// corpus carries coordinates.
    public static func nearest(
        toLatitude latitude: Double,
        longitude: Double,
        in cities: [City]
    ) -> (index: Int, city: City, distanceKm: Double)? {
        var best: (index: Int, city: City, distanceKm: Double)?
        for (index, city) in cities.enumerated() {
            guard let lat = city.lat, let lon = city.lon else { continue }
            let distance = haversineKm(lat1: latitude, lon1: longitude, lat2: lat, lon2: lon)
            if best == nil || distance < best!.distanceKm {
                best = (index, city, distance)
            }
        }
        return best
    }
}
