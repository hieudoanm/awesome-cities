import AppKit

/// The persistent bottom bar: a transparent, borderless, non-activating panel
/// pinned to the bottom edge of the screen so the selected city skyline floats
/// directly on top of the Dock. It stays visible when the main window closes
/// and survives space switches; clicks land without activating the app.
@MainActor
public final class BottomBarWindow: NSPanel {
    public static let barHeight: CGFloat = 110

    public init(contentView: NSView) {
        super.init(
            contentRect: NSRect(x: 0, y: 0, width: 1200, height: Self.barHeight),
            styleMask: [.borderless, .nonactivatingPanel],
            backing: .buffered,
            defer: false
        )
        isOpaque = false
        backgroundColor = .clear
        level = .floating
        collectionBehavior = [.canJoinAllSpaces, .stationary, .ignoresCycle]
        isMovable = false
        hidesOnDeactivate = false
        isReleasedWhenClosed = false
        contentView.frame = NSRect(x: 0, y: 0, width: 1200, height: Self.barHeight)
        contentView.autoresizingMask = [.width, .height]
        self.contentView = contentView
        positionOverDock()
        startDockTracking()
    }

    private var dockObserver: NSObjectProtocol?
    private var dockPoll: Timer?

    /// The Dock's size, position, and auto-hide state all reshape
    /// `visibleFrame` without any screen reconfiguration the system reliably
    /// notifies about — so the bar tracks two ways: the screen-parameters
    /// notification covers display rearrangement, and a slow poll covers the
    /// Dock size slider and auto-hide toggles. Repositioning only happens
    /// when the target frame actually differs, so the poll costs nothing in
    /// the steady state.
    private func startDockTracking() {
        dockObserver = NotificationCenter.default.addObserver(
            forName: NSApplication.didChangeScreenParametersNotification,
            object: nil,
            queue: .main
        ) { [weak self] _ in
            Task { @MainActor [weak self] in
                self?.positionOverDock()
            }
        }
        dockPoll = Timer.scheduledTimer(withTimeInterval: 1.5, repeats: true) { [weak self] _ in
            Task { @MainActor [weak self] in
                self?.repositionIfNeeded()
            }
        }
    }

    /// The one screen the bar is pinned to. `NSScreen.main` follows keyboard
    /// focus, so on multi-display setups it re-points at whichever screen the
    /// user is working on and the bar would wander between displays. The
    /// primary screen — `screens.first`, the display the arrangement keeps the
    /// menu bar on — is where the Dock lives, and it only changes when the
    /// user rearranges displays (which fires the parameters notification we
    /// already observe).
    public static func dockScreen() -> NSScreen? {
        NSScreen.screens.first ?? NSScreen.main
    }

    private func repositionIfNeeded() {
        guard let screen = Self.dockScreen() else { return }
        let target = NSRect(
            x: screen.frame.minX,
            y: screen.visibleFrame.minY,
            width: screen.frame.width,
            height: Self.barHeight
        )
        if frame != target {
            setFrame(target, display: true)
        }
    }

    /// Test seam — the tracked frame the dock geometry currently implies.
    var testDockTargetY: CGFloat? { Self.dockScreen()?.visibleFrame.minY }

    /// Pin the bar to the bottom of the primary screen — fixed to that one
    /// display no matter where focus roams: full width, its bottom edge flush
    /// with the top of the Dock area (`visibleFrame` already excludes the Dock
    /// when it is not auto-hidden).
    public func positionOverDock(screen: NSScreen? = BottomBarWindow.dockScreen()) {
        guard let screen else { return }
        let frame = NSRect(
            x: screen.frame.minX,
            y: screen.visibleFrame.minY,
            width: screen.frame.width,
            height: Self.barHeight
        )
        setFrame(frame, display: true)
    }

    /// Borderless non-activating panels are not key/main candidates by default;
    /// the bar never wants focus, but it must still accept mouse input.
    override public var canBecomeKey: Bool { false }
    override public var canBecomeMain: Bool { false }
}
