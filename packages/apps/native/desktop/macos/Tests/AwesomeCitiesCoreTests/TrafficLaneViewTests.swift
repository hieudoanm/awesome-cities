import AppKit
@testable import AwesomeCitiesCore
import XCTest

@MainActor
final class TrafficLaneViewTests: XCTestCase {
    func testConfigureSeedsBothDirections() {
        let lane = TrafficLaneView()
        lane.configure(vehicles: ["taxi", "car"], water: false)
        XCTAssertEqual(lane.testGroundCount, 2)
        XCTAssertFalse(lane.testMovers().contains { $0.sprite == "boat" })
        XCTAssertTrue(lane.testDirections.contains(.right))
        XCTAssertTrue(lane.testDirections.contains(.left))
    }

    func testIdenticalConfigureDoesNotResetAnimation() {
        let lane = TrafficLaneView()
        lane.configure(vehicles: ["taxi"], water: false)
        let movers = lane.testMovers()
        lane.configure(vehicles: ["taxi"], water: false)
        XCTAssertEqual(lane.testMovers(), movers)
    }

    func testMoversTravelInOppositeDirections() {
        let lane = TrafficLaneView()
        lane.configure(vehicles: ["taxi"], water: false)
        let before = lane.testMovers()
        lane.step()
        let after = lane.testMovers()
        for mover in before {
            guard let advanced = after.first(where: { $0.direction == mover.direction }) else { continue }
            switch mover.direction {
            case .right:
                XCTAssertGreaterThan(advanced.x, mover.x)
            case .left:
                XCTAssertLessThan(advanced.x, mover.x)
            }
        }
    }

    func testTrafficBuildsUpToMultipleMoversPerLane() {
        let lane = TrafficLaneView()
        lane.configure(vehicles: ["taxi"], water: false)
        lane.testZeroCooldowns()
        for _ in 0 ..< 600 {
            lane.step()
        }
        let ground = lane.testMovers().filter {
            $0.laneRow != TrafficLaneView.airplaneLaneRow && $0.laneRow != TrafficLaneView.helicopterLaneRow
        }
        let rightCount = ground.filter { $0.direction == .right }.count
        let leftCount = ground.filter { $0.direction == .left }.count
        XCTAssertGreaterThanOrEqual(rightCount, 1)
        XCTAssertGreaterThanOrEqual(leftCount, 1)
        XCTAssertLessThanOrEqual(rightCount, lane.maxPerLane)
        XCTAssertLessThanOrEqual(leftCount, lane.maxPerLane)
    }

    func testSameDirectionMoversNeverOverlap() {
        let lane = TrafficLaneView()
        lane.configure(vehicles: ["taxi"], water: false)
        lane.testZeroCooldowns()
        let width = 15.0 // taxi sprite width upper bound
        for _ in 0 ..< 800 {
            lane.step()
            for direction in [TrafficLaneView.Direction.right, .left] {
                let xs = lane.testMovers()
                    .filter { $0.direction == direction && $0.laneRow != TrafficLaneView.airplaneLaneRow && $0.laneRow != TrafficLaneView.helicopterLaneRow }
                    .map(\.x).sorted()
                for pair in zip(xs, xs.dropFirst()) {
                    XCTAssertGreaterThanOrEqual(
                        pair.1 - pair.0, width,
                        "same-direction movers closed to within one sprite width"
                    )
                }
            }
        }
    }

    func testAircraftEventuallySpawnsInEitherDirection() {
        let lane = TrafficLaneView()
        lane.configure(vehicles: ["car"], water: false)
        lane.testForceAircraftCountdown()
        lane.step()
        XCTAssertEqual(lane.testAirCount, 1)
        XCTAssertTrue(["airplane", "helicopter"].contains(lane.testAirSprite ?? ""))
    }

    func testClearEmptiesTheLane() {
        let lane = TrafficLaneView()
        lane.configure(vehicles: ["car"], water: false)
        lane.clear()
        XCTAssertEqual(lane.testGroundCount, 0)
        XCTAssertEqual(lane.testAirCount, 0)
    }

    func testFlippedSpriteDiffersFromOriginal() {
        guard let original = VehicleSprites.image(named: "airplane"),
              let flipped = VehicleSprites.image(named: "airplane", facingLeft: true)
        else { return XCTFail("missing airplane sprite") }
        XCTAssertEqual(original.size, flipped.size)
        XCTAssertNotEqual(original.tiffRepresentation, flipped.tiffRepresentation)
    }

    func testVehicleSpriteLoadsFromSourceTree() {
        XCTAssertNotNil(VehicleSprites.image(named: "tuktuk"))
        XCTAssertNotNil(VehicleSprites.image(named: "airplane"))
        XCTAssertNotNil(VehicleSprites.image(named: "helicopter"))
        XCTAssertNil(VehicleSprites.image(named: "definitely-not-a-sprite"))
    }

    func testCityDecodesVehiclesAndWater() throws {
        let json = """
        {
          "width": 180, "height": 60, "count": 1,
          "capitals": [{
            "country": "United Kingdom", "capital": "London",
            "file": "london.png", "environment": "river",
            "continent": "Europe", "region": "Northern Europe", "code": "GB",
            "is_capital": true, "lat": 51.5, "lon": -0.12,
            "timezone": "Europe/London",
            "vehicles": ["doubledecker", "taxi", "car"], "water": true
          }]
        }
        """
        let cities = try CityStore.decodeCities(from: Data(json.utf8))
        XCTAssertEqual(cities.first?.vehicles, ["doubledecker", "taxi", "car"])
        XCTAssertEqual(cities.first?.water, true)
    }

    func testCityVehiclesDefaultWhenAbsent() throws {
        let json = """
        {
          "capitals": [{
            "country": "Japan", "capital": "Tokyo",
            "file": "tokyo.png", "environment": "sea"
          }]
        }
        """
        let cities = try CityStore.decodeCities(from: Data(json.utf8))
        XCTAssertEqual(cities.first?.vehicles, [])
        XCTAssertEqual(cities.first?.water, false)
    }

    func testSlotTrafficConfiguredForCity() {
        let bar = CurrentCityBarView()
        let city = City(
            country: "United Kingdom",
            capital: "London",
            file: "london.png",
            environment: "river",
            vehicles: ["doubledecker"],
            water: true
        )
        bar.render(entries: [
            CurrentCityBarView.Entry(city: city, image: nil, weather: nil),
        ])
        let lane = bar.testTrafficLane
        XCTAssertGreaterThanOrEqual(lane.testGroundCount, 1)
        // one pinned city: the lane spans exactly that one slot
        XCTAssertEqual(lane.testLength, TrafficLaneView.segmentWidth * 1, accuracy: 0.1)
    }
}
