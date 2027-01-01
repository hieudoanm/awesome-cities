import AppKit

/// Animated vehicle traffic overlaying one bottom-bar slot. The static scene
/// stays in the image view underneath; this transparent layer moves the
/// country's vehicle sprites across the skyline in both directions — two
/// ground lanes (rightbound traffic on the near row, leftbound one pixel
/// further), boats for water cities, plus aircraft crossing the sky either
/// way. Sprites are authored facing right; leftbound movers draw a mirrored
/// copy. Motion is quantized to whole scene pixels so the pixel art stays
/// crisp. Every mover in a lane shares the lane speed, so same-direction
/// vehicles can never overlap — the entry-gap guard keeps spacing clean.
@MainActor
final class TrafficLaneView: NSView {
    /// Scene coordinate system shared with the artwork: 180 px wide per city
    /// segment, 60 px tall, row 0 at top. The lane length stretches when one
    /// lane spans several city segments end-to-end in the strip.
    static let segmentWidth = 180.0
    static let sceneHeight = 60.0

    enum Direction: Double {
        case right = 1
        case left = -1
    }

    struct Mover: Equatable {
        var sprite: String
        var x: Double // scene px, sprite's left edge — negative while entering
        var direction: Direction
        var laneRow: Int // scene row the sprite bottom sits on
    }

    private(set) var vehicles: [String] = []
    private(set) var water = false
    private(set) var movers: [Mover] = []
    private var spawnCooldown: [Direction: Int] = [.right: 0, .left: 30]
    private var ticksUntilAircraft = Int.random(in: 40 ... 150)

    /// Lane length in scene px — one city segment by default, stretched to
    /// cover the whole strip when vehicles travel across cities.
    private(set) var length = TrafficLaneView.segmentWidth

    /// Movers per direction scale with the lane length: a strip three cities
    /// wide comfortably carries more traffic than a lone skyline.
    var maxPerLane: Int { max(2, Int((length / Self.segmentWidth).rounded())) + 1 }

    /// Aircraft cross the sky up to two at a time.
    static let maxAircraft = 2

    override init(frame: NSRect) {
        super.init(frame: frame)
    }

    @available(*, unavailable)
    required init?(coder _: NSCoder) {
        fatalError("init(coder:) is not supported")
    }

    static let nearLaneRow = 59
    static let farLaneRow = 57
    static let airplaneLaneRow = 20
    static let helicopterLaneRow = 28

    static let rightLaneSpeed = 1.1
    static let leftLaneSpeed = 1.2

    /// Reconfigure for a new city set. Repeated renders of the same spec must
    /// not reset the animation, so identical inputs are ignored.
    func configure(vehicles newVehicles: [String], water isWater: Bool, length newLength: Double? = nil) {
        let laneLength = newLength ?? Self.segmentWidth
        guard newVehicles != vehicles || isWater != water || laneLength != length else { return }
        vehicles = newVehicles
        water = isWater
        length = laneLength
        movers = []
        spawnCooldown = [.right: 0, .left: 30]
        // seed one mover per direction mid-lane so the bar never starts lifeless
        for direction in [Direction.right, .left] {
            if let sprite = nextGroundSprite() {
                movers.append(spawnedMover(
                    sprite: sprite,
                    direction: direction,
                    x: midLaneSeed(for: direction)
                ))
            }
        }
        setNeedsDisplay(bounds)
    }

    func clear() {
        vehicles = []
        water = false
        movers = []
        setNeedsDisplay(bounds)
    }

    /// One animation tick — driven by the bar's shared timer at ~15fps.
    func step() {
        let speed: [Direction: Double] = [
            .right: Self.rightLaneSpeed,
            .left: Self.leftLaneSpeed,
        ]
        movers = movers.compactMap { mover in
            var advanced = mover
            advanced.x += (speed[mover.direction] ?? 1) * mover.direction.rawValue
            return exited(advanced) ? nil : advanced
        }

        for direction in [Direction.right, .left] {
            let lane = movers.filter { $0.direction == direction && isGroundLane($0) }
            guard lane.count < maxPerLane else { continue }
            if (spawnCooldown[direction] ?? 0) > 0 {
                spawnCooldown[direction] = (spawnCooldown[direction] ?? 0) - 1
                continue
            }
            // never spawn into the tail of a mover still entering the lane
            if let last = lane.last, !clearedEntry(last) { continue }
            if let sprite = nextGroundSprite() {
                movers.append(spawnedMover(sprite: sprite, direction: direction, x: entryX(for: direction, sprite: sprite)))
                spawnCooldown[direction] = Int.random(in: 15 ... 60)
            }
        }

        let aircraft = movers.filter { !isGroundLane($0) }
        if aircraft.count < Self.maxAircraft {
            if ticksUntilAircraft > 0 {
                ticksUntilAircraft -= 1
            } else {
                let airplane = Int.random(in: 0 ..< 3) != 0
                let direction: Direction = Bool.random() ? .right : .left
                let sprite = airplane ? "airplane" : "helicopter"
                movers.append(Mover(
                    sprite: sprite,
                    x: entryX(for: direction, sprite: sprite),
                    direction: direction,
                    laneRow: airplane ? Self.airplaneLaneRow : Self.helicopterLaneRow
                ))
                ticksUntilAircraft = Int.random(in: 120 ... 400)
            }
        }

        if !movers.isEmpty {
            setNeedsDisplay(bounds)
        }
    }

    override func hitTest(_: NSPoint) -> NSView? { nil }

    override func draw(_: NSRect) {
        guard !movers.isEmpty else { return }
        NSGraphicsContext.current?.imageInterpolation = .none
        // without an explicit clip AppKit happily draws beyond the view's
        // frame — sprites would stay visible crossing the transparent gaps
        // between slots instead of vanishing at the skyline edge
        NSBezierPath(rect: bounds).addClip()
        let scale = bounds.width / length
        for mover in movers {
            let facingLeft = mover.direction == .left
            guard let image = VehicleSprites.image(named: mover.sprite, facingLeft: facingLeft) else { continue }
            let size = NSSize(
                width: (image.size.width * scale).rounded(),
                height: (image.size.height * scale).rounded()
            )
            // scene rows count from the top; the view's y axis points up
            let x = mover.x.rounded() * scale
            let y = (Self.sceneHeight - Double(mover.laneRow)) * scale
            image.draw(
                in: NSRect(x: x, y: y, width: size.width, height: size.height),
                from: .zero,
                operation: .sourceOver,
                fraction: 1
            )
        }
    }

    // MARK: - lane geometry

    private func isGroundLane(_ mover: Mover) -> Bool {
        mover.laneRow == Self.nearLaneRow || mover.laneRow == Self.farLaneRow
    }

    private func laneRow(for direction: Direction) -> Int {
        direction == .right ? Self.nearLaneRow : Self.farLaneRow
    }

    private func entryX(for direction: Direction, sprite: String) -> Double {
        direction == .right
            ? -spriteWidth(named: sprite)
            : length
    }

    private func midLaneSeed(for direction: Direction) -> Double {
        direction == .right
            ? Double.random(in: 10 ... length * 0.45)
            : Double.random(in: length * 0.55 ... length - 10)
    }

    private func spawnedMover(sprite: String, direction: Direction, x: Double) -> Mover {
        Mover(sprite: sprite, x: x, direction: direction, laneRow: laneRow(for: direction))
    }

    private func exited(_ mover: Mover) -> Bool {
        switch mover.direction {
        case .right:
            return mover.x > length + 2
        case .left:
            return mover.x < -spriteWidth(named: mover.sprite) - 2
        }
    }

    /// The freshest mover in a lane must clear its own width plus breathing
    /// room before the next one may enter, so same-direction sprites never overlap.
    private func clearedEntry(_ mover: Mover) -> Bool {
        let width = spriteWidth(named: mover.sprite)
        switch mover.direction {
        case .right:
            return mover.x > width + 26
        case .left:
            return mover.x < length - width - 26
        }
    }

    private func nextGroundSprite() -> String? {
        vehicles.randomElement()
    }

    private func spriteWidth(named name: String) -> Double {
        guard let width = VehicleSprites.image(named: name)?.size.width else { return 12 }
        return Double(width)
    }

    // MARK: - test seams

    var testGroundCount: Int { movers.filter { isGroundLane($0) }.count }
    var testAirCount: Int { movers.filter { !isGroundLane($0) }.count }
    var testGroundX: Double { movers.first(where: { isGroundLane($0) })?.x ?? .nan }
    var testAirSprite: String? { movers.first(where: { !isGroundLane($0) })?.sprite }
    var testDirections: [Direction] { movers.map(\.direction) }
    var testLength: Double { length }
    func testForceAircraftCountdown() { ticksUntilAircraft = 0 }
    func testZeroCooldowns() { spawnCooldown = [:] }
    func testMovers() -> [Mover] { movers }
}
