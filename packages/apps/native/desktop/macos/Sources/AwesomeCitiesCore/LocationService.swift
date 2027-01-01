import CoreLocation

/// One-shot user-location lookup for nearest-city detection. Requests a single
/// fix at launch and then stops; no continuous tracking, nothing persisted.
@MainActor
public final class LocationService: NSObject {
    public var onLocation: ((Double, Double) -> Void)?
    public var onUnavailable: (() -> Void)?

    private let manager = CLLocationManager()
    private var completed = false

    override public init() {
        super.init()
        manager.delegate = self
        manager.desiredAccuracy = kCLLocationAccuracyKilometer
    }

    /// Ask for a single location fix, prompting for authorization if needed.
    /// Safe to call once per launch; later calls are ignored after a result.
    public func requestOnce() {
        guard !completed else { return }
        switch manager.authorizationStatus {
        case .authorizedAlways, .authorizedWhenInUse:
            manager.requestLocation()
        case .notDetermined:
            manager.requestWhenInUseAuthorization()
        case .denied, .restricted:
            completed = true
            onUnavailable?()
        @unknown default:
            completed = true
            onUnavailable?()
        }
    }
}

extension LocationService: @preconcurrency CLLocationManagerDelegate {
    public func locationManagerDidChangeAuthorization(_ manager: CLLocationManager) {
        guard !completed else { return }
        switch manager.authorizationStatus {
        case .authorizedAlways, .authorizedWhenInUse:
            manager.requestLocation()
        case .denied, .restricted:
            completed = true
            onUnavailable?()
        default:
            break
        }
    }

    public func locationManager(_: CLLocationManager, didUpdateLocations locations: [CLLocation]) {
        guard !completed, let fix = locations.last else { return }
        completed = true
        manager.stopUpdatingLocation()
        onLocation?(fix.coordinate.latitude, fix.coordinate.longitude)
    }

    public func locationManager(_: CLLocationManager, didFailWithError _: Error) {
        guard !completed else { return }
        completed = true
        onUnavailable?()
    }
}
