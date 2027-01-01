import AppKit
import AwesomeCitiesCore

@MainActor
final class AppDelegate: NSObject, NSApplicationDelegate {
    private var window: TouchBarWindow?
    private var keyMonitor: Any?

    private let cityStore = CityStore()
    private lazy var selection = CitySelectionController(cities: cityStore.cities)
    private lazy var touchBarController = TouchBarController(
        cityStore: cityStore,
        selection: selection
    )
    private let detailView = CityDetailView()
    private let locationService = LocationService()
    private let locationLabel = NSTextField(labelWithString: "")
    private let weatherLabel = NSTextField(labelWithString: "")
    private let weatherIconView = NSImageView()
    private var weatherTask: Task<Void, Never>?
    private var statusItem: NSStatusItem?
    private var currentWeather: WeatherCondition?
    private let continentPopup = NSPopUpButton(frame: .zero, pullsDown: false)
    private let cityPopup = NSPopUpButton(frame: .zero, pullsDown: false)
    private let titleLabel = NSTextField(labelWithString: "AwesomeCities Capitals")
    private let hintLabel = NSTextField(labelWithString: "")

    func applicationDidFinishLaunching(_: Notification) {
        NSApp.setActivationPolicy(.regular)
        installMenu()
        configureContinentPopup()
        configureGroupedCityPopup()

        let mainWindow = TouchBarWindow(
            contentRect: NSRect(x: 0, y: 0, width: 640, height: 430),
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

        selection.onChange = { [weak self] in
            self?.render()
        }
        touchBarController.onSelectCity = { [weak self] index in
            self?.selection.select(index: index)
        }
        detailView.onPrevious = { [weak self] in
            self?.selection.move(by: -1)
        }
        detailView.onNext = { [weak self] in
            self?.selection.move(by: 1)
        }
        detailView.onRandom = { [weak self] in
            self?.selection.selectRandom()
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
        let openItem = NSMenuItem(
            title: "Open AwesomeCities",
            action: #selector(reopenWindow),
            keyEquivalent: ""
        )
        openItem.target = self
        let quitItem = NSMenuItem(
            title: "Quit AwesomeCities",
            action: #selector(quitApplication),
            keyEquivalent: "q"
        )
        quitItem.target = self
        menu.addItem(openItem)
        menu.addItem(.separator())
        menu.addItem(quitItem)
        item.menu = menu
        statusItem = item
        updateStatusItem()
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

    @objc private func reopenWindow() {
        NSApp.setActivationPolicy(.regular)
        window?.makeKeyAndOrderFront(nil)
        NSApp.activate(ignoringOtherApps: true)
    }

    private func configureContinentPopup() {
        continentPopup.removeAllItems()
        continentPopup.addItem(withTitle: "All Continents")
        continentPopup.addItems(withTitles: selection.availableContinents)
        continentPopup.target = self
        continentPopup.action = #selector(selectContinent(_:))
        continentPopup.font = .systemFont(ofSize: 13)
        continentPopup.widthAnchor.constraint(equalToConstant: 170).isActive = true
    }

    private func configureGroupedCityPopup() {
        cityPopup.removeAllItems()
        guard let menu = cityPopup.menu else { return }
        for continent in selection.availableContinents {
            let header = NSMenuItem(title: continent, action: nil, keyEquivalent: "")
            header.isEnabled = false
            header.attributedTitle = NSAttributedString(
                string: continent.uppercased(),
                attributes: [
                    .font: NSFont.systemFont(ofSize: 11, weight: .bold),
                    .foregroundColor: NSColor.secondaryLabelColor,
                ]
            )
            menu.addItem(header)
            for (index, city) in cityStore.cities.enumerated() where city.continent == continent {
                let item = NSMenuItem(title: "  \(city.displayName)", action: nil, keyEquivalent: "")
                item.representedObject = index
                item.toolTip = "\(city.capital), \(city.country) — \(continent)"
                menu.addItem(item)
            }
        }
        cityPopup.target = self
        cityPopup.action = #selector(selectPopupCity(_:))
        cityPopup.font = .systemFont(ofSize: 13)
        cityPopup.widthAnchor.constraint(equalToConstant: 360).isActive = true
        cityPopup.isEnabled = !cityStore.cities.isEmpty
    }

    private func makeContentView() -> NSView {
        titleLabel.font = .systemFont(ofSize: 28, weight: .bold)
        titleLabel.alignment = .center
        hintLabel.font = .systemFont(ofSize: 11)
        hintLabel.textColor = .secondaryLabelColor
        hintLabel.alignment = .center

        let pickerRow = NSStackView(views: [continentPopup, cityPopup])
        pickerRow.orientation = .horizontal
        pickerRow.spacing = 10

        locationLabel.font = .systemFont(ofSize: 11, weight: .medium)
        locationLabel.textColor = .labelColor
        locationLabel.lineBreakMode = .byTruncatingTail
        weatherLabel.font = .systemFont(ofSize: 11, weight: .medium)
        weatherLabel.textColor = .labelColor
        weatherIconView.imageScaling = .scaleProportionallyDown
        weatherIconView.symbolConfiguration = NSImage.SymbolConfiguration(pointSize: 11, weight: .medium)
        weatherIconView.contentTintColor = .labelColor
        weatherIconView.setContentHuggingPriority(.required, for: .horizontal)

        let bottomSpacer = NSView()
        bottomSpacer.setContentHuggingPriority(.defaultLow, for: .horizontal)
        let bottomBar = NSStackView(views: [locationLabel, weatherIconView, weatherLabel, bottomSpacer, hintLabel])
        bottomBar.orientation = .horizontal
        bottomBar.spacing = 12
        bottomBar.alignment = .centerY

        let content = NSStackView(views: [
            titleLabel,
            pickerRow,
            detailView,
            bottomBar,
        ])
        content.orientation = .vertical
        content.alignment = .centerX
        content.spacing = 12
        content.edgeInsets = NSEdgeInsets(top: 34, left: 30, bottom: 22, right: 30)
        bottomBar.widthAnchor.constraint(equalTo: content.widthAnchor, constant: -60).isActive = true
        return GlassEffect.windowBackground(containing: content)
    }

    private func render() {
        let city = selection.selectedCity
        detailView.render(
            city: city,
            image: city.flatMap { cityStore.image(for: $0) },
            positionText: selection.positionText
        )
        if let item = cityPopup.itemArray.first(where: {
            ($0.representedObject as? Int) == selection.selectedIndex
        }) {
            cityPopup.select(item)
        }
        if let selectedContinent = selection.selectedContinent,
           let continentIndex = selection.availableContinents.firstIndex(of: selectedContinent)
        {
            continentPopup.selectItem(at: continentIndex + 1)
        } else {
            continentPopup.selectItem(at: 0)
        }

        if let loadError = cityStore.loadError {
            hintLabel.stringValue = loadError
        } else if let countriesLoadError = cityStore.countriesLoadError {
            hintLabel.stringValue = countriesLoadError
        } else {
            let missing = cityStore.missingImageFiles().count
            let assetState = missing == 0 ? "all artwork bundled" : "\(missing) images missing"
            let scope = selection.selectedContinent ?? "all continents"
            hintLabel.stringValue =
                "\(scope) · swipe the Touch Bar scrubber · ←/→ navigate · space random · \(assetState)"
        }
        touchBarController.render()
        refreshWeather()
    }

    /// Weather follows the selected city. Latest-wins: a slow response for a
    /// city the user has already navigated away from is discarded.
    private func refreshWeather() {
        weatherTask?.cancel()
        guard let city = selection.selectedCity,
              let lat = city.lat,
              let lon = city.lon
        else {
            applyWeather(nil)
            return
        }
        weatherTask = Task { [weak self] in
            guard let self else { return }
            let condition = try? await WeatherService.fetch(latitude: lat, longitude: lon)
            guard !Task.isCancelled else { return }
            applyWeather(condition)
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
            let km = Int(nearest.distanceKm.rounded())
            locationLabel.stringValue =
                "Near you: \(nearest.city.capital) — \(nearest.city.country) · ~\(km) km"
        }
        locationService.onUnavailable = { [weak self] in
            self?.locationLabel.stringValue = ""
        }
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

    @objc private func selectContinent(_ sender: NSPopUpButton) {
        let index = sender.indexOfSelectedItem
        guard index > 0 else {
            selection.selectContinent(nil)
            return
        }
        let continentIndex = index - 1
        guard selection.availableContinents.indices.contains(continentIndex) else { return }
        selection.selectContinent(selection.availableContinents[continentIndex])
    }

    @objc private func selectPopupCity(_ sender: NSPopUpButton) {
        guard let index = sender.selectedItem?.representedObject as? Int else { return }
        selection.select(index: index)
    }

    @objc private func quitApplication() {
        NSApp.terminate(nil)
    }
}
