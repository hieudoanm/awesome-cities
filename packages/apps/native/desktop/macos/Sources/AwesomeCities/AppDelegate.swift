import AppKit
import AwesomeCitiesCore

@MainActor
final class AppDelegate: NSObject, NSApplicationDelegate, NSMenuDelegate {
    private var window: TouchBarWindow?
    private var keyMonitor: Any?

    private let cityStore = CityStore()
    private lazy var selection = CitySelectionController(cities: cityStore.cities)
    private lazy var touchBarController = TouchBarController(
        cityStore: cityStore,
        selection: selection
    )
    private let detailView = CityDetailView()
    private let pinRackView = PinRackView()
    private let locationService = LocationService()
    private let cityNameLabel = NSTextField(labelWithString: "")
    private let weatherLabel = NSTextField(labelWithString: "")
    private let weatherIconView = NSImageView()
    private let currentCityBar = CurrentCityBarView()
    private lazy var pinnedCities = PinnedCities()
    /// Set when the picker was opened from an empty "+" dock slot: the next
    /// row selection pins the city into the rack instead of only selecting it.
    private var pinNextSelection = false
    private var bottomBarWindow: BottomBarWindow?
    private var weatherTask: Task<Void, Never>?
    private var statusItem: NSStatusItem?
    private var currentWeather: WeatherCondition?
    private var weatherByCity: [String: WeatherCondition] = [:]
    private let chooseCityButton = NSButton(title: "Choose City…", target: nil, action: nil)
    private let pinCityButton = NSButton(title: "Pin to Dock", target: nil, action: nil)
    private lazy var cityPickerController = CityPickerWindowController(
        cityStore: cityStore,
        selection: selection
    )
    private let titleLabel = NSTextField(labelWithString: "AwesomeCities")

    func applicationDidFinishLaunching(_: Notification) {
        NSApp.setActivationPolicy(.regular)
        installMenu()

        let mainWindow = TouchBarWindow(
            contentRect: NSRect(x: 0, y: 0, width: 640, height: 520),
            styleMask: [.titled, .closable, .miniaturizable, .resizable, .fullSizeContentView],
            backing: .buffered,
            defer: false
        )
        mainWindow.title = "AwesomeCities"
        mainWindow.titleVisibility = .hidden
        mainWindow.titlebarAppearsTransparent = true
        mainWindow.isOpaque = false
        mainWindow.backgroundColor = .clear
        mainWindow.isReleasedWhenClosed = false
        mainWindow.contentView = makeContentView()
        mainWindow.center()

        let touchBar = touchBarController.makeTouchBar()
        NSApp.touchBar = touchBar
        mainWindow.touchBarProvider = touchBarController
        mainWindow.touchBar = touchBar
        window = mainWindow

        if UserDefaults.standard.object(forKey: Self.touchBarPinKey) as? Bool ?? true {
            touchBarController.pinToControlStrip()
        }

        selection.onChange = { [weak self] in
            self?.render()
        }
        pinRackView.onAddCity = { [weak self] in
            guard let self else { return }
            NSApp.setActivationPolicy(.regular)
            showCityPicker()
            pinNextSelection = true
        }
        pinRackView.onSelectCity = { [weak self] city in
            guard let self,
                  let index = selection.cities.firstIndex(of: city)
            else { return }
            selection.select(index: index)
        }
        pinRackView.onUnpinCity = { [weak self] city in
            self?.pinnedCities.toggle(city)
        }

        cityPickerController.onSelectCity = { [weak self] index in
            guard let self else { return }
            selection.select(index: index)
            if pinNextSelection {
                pinNextSelection = false
                if let city = selection.selectedCity, !pinnedCities.isPinned(city) {
                    pinnedCities.toggle(city)
                }
            }
        }
        cityPickerController.pinnedCities = pinnedCities
        pinnedCities.onChange = { [weak self] in
            self?.render()
        }
        installBottomBar()
        currentCityBar.onAddCity = { [weak self] in
            guard let self else { return }
            NSApp.setActivationPolicy(.regular)
            window?.makeKeyAndOrderFront(nil)
            showCityPicker()
            pinNextSelection = true
        }

        installKeyboardMonitor()
        observeWindowClose(mainWindow)
        render()
        startLocationDetection()
        mainWindow.makeKeyAndOrderFront(nil)
        NSApp.activate(ignoringOtherApps: true)
    }

    func applicationShouldTerminateAfterLastWindowClosed(_: NSApplication) -> Bool {
        // Closing the window does not quit the app: it becomes a menu-bar
        // presence carrying the current weather instead.
        false
    }

    private func observeWindowClose(_ mainWindow: NSWindow) {
        NotificationCenter.default.addObserver(
            forName: NSWindow.willCloseNotification,
            object: mainWindow,
            queue: .main
        ) { [weak self] _ in
            Task { @MainActor [weak self] in
                self?.enterMenuBarMode()
            }
        }
    }

    private func enterMenuBarMode() {
        NSApp.setActivationPolicy(.accessory)
        guard statusItem == nil else { return }
        let item = NSStatusBar.system.statusItem(withLength: NSStatusItem.variableLength)
        let menu = NSMenu()
        menu.delegate = self
        rebuildStatusMenu(menu)
        item.menu = menu
        statusItem = item
        updateStatusItem()
    }

    /// City rows first — up to three, the pinned world clock or the selected
    /// fallback — then a separator and the window/quit controls. Rebuilt from
    /// scratch on every opening so pins, times, and temperatures are current.
    private func rebuildStatusMenu(_ menu: NSMenu) {
        menu.removeAllItems()
        for city in displayCities {
            let row = CityMenuRowView(city: city, weather: weatherByCity[city.file])
            let item = NSMenuItem()
            item.view = row
            item.target = self
            item.action = #selector(selectMenuCity(_:))
            item.representedObject = city.file
            menu.addItem(item)
        }
        menu.addItem(.separator())
        let openItem = NSMenuItem(
            title: "Open AwesomeCities",
            action: #selector(reopenWindow),
            keyEquivalent: ""
        )
        openItem.target = self
        menu.addItem(openItem)
        let stripItem = NSMenuItem(
            title: "Pin Touch Bar in Control Strip",
            action: #selector(toggleControlStripPin),
            keyEquivalent: ""
        )
        stripItem.target = self
        stripItem.state = touchBarController.isPinnedToControlStrip ? .on : .off
        menu.addItem(stripItem)
        menu.addItem(.separator())
        let quitItem = NSMenuItem(
            title: "Quit AwesomeCities",
            action: #selector(quitApplication),
            keyEquivalent: "q"
        )
        quitItem.target = self
        menu.addItem(quitItem)
    }

    /// NSMenuDelegate — refresh as the menu opens; the rows are transient, so
    /// a rebuild per opening is the whole clock strategy for the dropdown.
    func menuNeedsUpdate(_ menu: NSMenu) {
        rebuildStatusMenu(menu)
    }

    @objc private func selectMenuCity(_ sender: NSMenuItem) {
        guard let file = sender.representedObject as? String else { return }
        selection.select(file: file)
    }

    private func updateStatusItem() {
        guard let button = statusItem?.button else { return }
        if let weather = currentWeather {
            button.image = NSImage(
                systemSymbolName: weather.symbolName,
                accessibilityDescription: weather.summary
            )
            button.imagePosition = .imageLeft
            button.title = weather.temperatureText
        } else {
            button.image = NSImage(
                systemSymbolName: "building.2.fill",
                accessibilityDescription: "AwesomeCities"
            )
            button.title = ""
        }
    }

    private static let touchBarPinKey = "touchBarControlStripPinned"

    @objc private func toggleControlStripPin() {
        if touchBarController.isPinnedToControlStrip {
            touchBarController.unpinFromControlStrip()
            UserDefaults.standard.set(false, forKey: Self.touchBarPinKey)
        } else {
            touchBarController.pinToControlStrip()
            UserDefaults.standard.set(true, forKey: Self.touchBarPinKey)
        }
    }

    @objc private func reopenWindow() {
        NSApp.setActivationPolicy(.regular)
        window?.makeKeyAndOrderFront(nil)
        NSApp.activate(ignoringOtherApps: true)
    }

    private func makeContentView() -> NSView {
        titleLabel.font = .systemFont(ofSize: 28, weight: .bold)
        titleLabel.alignment = .center

        chooseCityButton.target = self
        chooseCityButton.action = #selector(showCityPicker)
        chooseCityButton.widthAnchor.constraint(equalToConstant: 190).isActive = true
        pinCityButton.target = self
        pinCityButton.action = #selector(togglePinCurrentCity)
        let pickerRow = NSStackView(views: [chooseCityButton, pinCityButton])
        pickerRow.orientation = .horizontal
        pickerRow.spacing = 10

        cityNameLabel.font = .systemFont(ofSize: 11, weight: .semibold)
        cityNameLabel.textColor = .labelColor
        cityNameLabel.lineBreakMode = .byTruncatingTail
        weatherLabel.font = .systemFont(ofSize: 11, weight: .medium)
        weatherLabel.textColor = .labelColor
        weatherIconView.imageScaling = .scaleProportionallyDown
        weatherIconView.symbolConfiguration = NSImage.SymbolConfiguration(pointSize: 11, weight: .medium)
        weatherIconView.contentTintColor = .labelColor
        weatherIconView.setContentHuggingPriority(.required, for: .horizontal)

        let bottomBar = NSStackView(views: [cityNameLabel, weatherIconView, weatherLabel])
        bottomBar.orientation = .horizontal
        bottomBar.spacing = 8
        bottomBar.alignment = .centerY

        let content = NSStackView(views: [
            titleLabel,
            pickerRow,
            detailView,
            pinRackView,
            bottomBar,
        ])
        content.orientation = .vertical
        content.alignment = .centerX
        content.spacing = 12
        content.edgeInsets = NSEdgeInsets(top: 34, left: 30, bottom: 22, right: 30)
        return GlassEffect.windowBackground(containing: content)
    }

    /// What the Touch Bar and bottom bar present: the pinned cities ordered
    /// west-to-east by timezone, or the single selected city when the rack is
    /// empty — the first-run experience stays unchanged.
    private var displayCities: [City] {
        let pinned = pinnedCities.orderedCities(from: cityStore.cities)
        if !pinned.isEmpty { return pinned }
        return selection.selectedCity.map { [$0] } ?? []
    }

    private func render() {
        let city = selection.selectedCity
        let image = city.flatMap { cityStore.image(for: $0) }
        detailView.render(
            city: city,
            image: image,
            positionText: selection.positionText
        )
        if cityPickerController.window?.isVisible == true {
            cityPickerController.reloadData()
        }

        if let city {
            cityNameLabel.stringValue = city.displayName
        } else if let loadError = cityStore.loadError {
            cityNameLabel.stringValue = loadError
        } else if let countriesLoadError = cityStore.countriesLoadError {
            cityNameLabel.stringValue = countriesLoadError
        } else {
            cityNameLabel.stringValue = ""
        }
        touchBarController.render(cities: displayCities)
        syncPinButton()
        renderCityBar()
        refreshWeather()
    }

    private func renderCityBar() {
        currentCityBar.render(
            entries: displayCities.map { city in
                CurrentCityBarView.Entry(
                    city: city,
                    image: cityStore.image(for: city),
                    weather: weatherByCity[city.file]
                )
            }
        )
        // The rack is a management surface: it shows actual pins only, never
        // the selected-city fallback, so empty "+" slots really mean empty.
        pinRackView.render(
            entries: pinnedCities.orderedCities(from: cityStore.cities).map { city in
                PinRackView.Entry(city: city, image: cityStore.image(for: city))
            }
        )
    }

    private func installBottomBar() {
        let bar = BottomBarWindow(contentView: currentCityBar)
        bar.orderFrontRegardless()
        bottomBarWindow = bar
    }

    /// Weather follows the selected city. Latest-wins: a slow response for a
    /// city the user has already navigated away from is discarded.
    private func refreshWeather() {
        weatherTask?.cancel()
        let targets: [(file: String, lat: Double, lon: Double)] = displayCities.compactMap { city in
            guard let lat = city.lat, let lon = city.lon else { return nil }
            return (city.file, lat, lon)
        }
        guard !targets.isEmpty else {
            weatherByCity = [:]
            applyWeather(nil)
            return
        }
        weatherTask = Task { [weak self] in
            guard let self else { return }
            var results: [String: WeatherCondition] = [:]
            await withTaskGroup(of: (String, WeatherCondition?).self) { group in
                for target in targets {
                    group.addTask {
                        let condition = try? await WeatherService.fetch(
                            latitude: target.lat,
                            longitude: target.lon
                        )
                        return (target.file, condition)
                    }
                }
                for await (file, condition) in group {
                    if let condition { results[file] = condition }
                }
            }
            guard !Task.isCancelled else { return }
            weatherByCity = results
            applyWeather(results[selection.selectedCity?.file ?? ""])
        }
    }

    private func applyWeather(_ condition: WeatherCondition?) {
        currentWeather = condition
        if let condition {
            weatherLabel.stringValue = "\(condition.temperatureText) \(condition.summary)"
            weatherIconView.image = NSImage(
                systemSymbolName: condition.symbolName,
                accessibilityDescription: condition.summary
            )
        } else {
            weatherLabel.stringValue = ""
            weatherIconView.image = nil
        }
        touchBarController.renderWeather(condition)
        renderCityBar()
        updateStatusItem()
    }

    private func startLocationDetection() {
        locationService.onLocation = { [weak self] latitude, longitude in
            guard let self else { return }
            guard let nearest = NearestCity.nearest(
                toLatitude: latitude,
                longitude: longitude,
                in: cityStore.cities
            ) else { return }
            selection.select(index: nearest.index)
        }
        locationService.onUnavailable = {}
        locationService.requestOnce()
    }

    private func installKeyboardMonitor() {
        keyMonitor = NSEvent.addLocalMonitorForEvents(matching: .keyDown) {
            [weak self] event in
            guard let self else { return event }
            return handleKeyDown(event)
        }
    }

    private func handleKeyDown(_ event: NSEvent) -> NSEvent? {
        let modifiers = event.modifierFlags.intersection([.command, .option, .control, .shift])
        if window?.isKeyWindow == true, modifiers == [.command], event.keyCode == 3 {
            showCityPicker()
            return nil
        }
        guard window?.isKeyWindow == true,
              event.modifierFlags.intersection([.command, .option, .control]).isEmpty
        else { return event }

        switch event.keyCode {
        case 123:
            selection.move(by: -1)
            return nil
        case 124:
            selection.move(by: 1)
            return nil
        case 49:
            if !event.isARepeat { selection.selectRandom() }
            return nil
        default:
            return event
        }
    }

    private func installMenu() {
        let mainMenu = NSMenu()
        let appMenuItem = NSMenuItem()
        let appMenu = NSMenu()
        let quitItem = NSMenuItem(
            title: "Quit AwesomeCities",
            action: #selector(quitApplication),
            keyEquivalent: "q"
        )
        quitItem.target = self
        appMenu.addItem(quitItem)
        appMenuItem.submenu = appMenu
        mainMenu.addItem(appMenuItem)
        NSApp.mainMenu = mainMenu
    }

    @objc private func togglePinCurrentCity() {
        guard let city = selection.selectedCity else { return }
        pinnedCities.toggle(city)
    }

    private func syncPinButton() {
        guard let city = selection.selectedCity else {
            pinCityButton.title = "Pin to Dock"
            pinCityButton.isEnabled = false
            return
        }
        let pinned = pinnedCities.isPinned(city)
        if pinned {
            pinCityButton.title = "Unpin from Dock"
            pinCityButton.isEnabled = true
        } else if pinnedCities.isFull {
            pinCityButton.title = "Dock Full (3/3)"
            pinCityButton.isEnabled = false
        } else {
            pinCityButton.title = "Pin to Dock"
            pinCityButton.isEnabled = true
        }
    }

    @objc private func showCityPicker() {
        pinNextSelection = false
        cityPickerController.show()
        NSApp.activate(ignoringOtherApps: true)
    }

    @objc private func quitApplication() {
        NSApp.terminate(nil)
    }
}
