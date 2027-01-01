import AppKit

/// Separate searchable city picker. The outline groups cities under their
/// country so the default list stays short — single-city countries are
/// selectable rows of their own, multi-city countries expand inline. Search
/// or an explicit country selection flattens the list back to matching city
/// rows. Choosing a row updates the global selection.
@MainActor
public final class CityPickerWindowController: NSWindowController {
    private static let cellIdentifier = NSUserInterfaceItemIdentifier("city-picker-cell")
    private static let groupIdentifier = NSUserInterfaceItemIdentifier("country-group-cell")

    public var onSelectCity: ((Int) -> Void)?
    public var pinnedCities: PinnedCities?

    private let cityStore: CityStore
    private let selection: CitySelectionController
    private lazy var filterBar = CityPickerFilterBarView(
        continents: selection.availableContinents
    )
    private let resultLabel = NSTextField(labelWithString: "")
    private let outlineView = NSOutlineView()
    private var filteredIndices: [Int] = []
    private var flatMode = true
    private var topLevelItems: [PickerItem] = []
    private var groupChildren: [String: [Int]] = [:]
    private var expandedCountries = Set<String>()
    private var syncingSelection = false
    private var selectedRegion: String?
    private var selectedCountry: String?

    private enum PickerItem: Hashable {
        case group(String)
        case city(Int)
    }

    public init(cityStore: CityStore, selection: CitySelectionController) {
        self.cityStore = cityStore
        self.selection = selection
        let pickerWindow = NSWindow(
            contentRect: NSRect(x: 0, y: 0, width: 780, height: 520),
            styleMask: [.titled, .closable, .miniaturizable, .resizable],
            backing: .buffered,
            defer: false
        )
        pickerWindow.title = "Choose City"
        pickerWindow.minSize = NSSize(width: 640, height: 380)
        pickerWindow.isReleasedWhenClosed = false
        super.init(window: pickerWindow)
        configureWindow()
        reloadData()
    }

    @available(*, unavailable)
    public required init?(coder _: NSCoder) {
        fatalError("init(coder:) is not supported")
    }

    public func show() {
        reloadData()
        showWindow(nil)
        window?.makeKeyAndOrderFront(nil)
        window?.makeFirstResponder(filterBar.searchField)
    }

    public func reloadData() {
        reconcileFilterOptions()
        filteredIndices = CityPickerFilter.indices(
            cities: selection.cities,
            query: filterBar.searchField.stringValue,
            continent: selection.selectedContinent,
            region: selectedRegion,
            country: selectedCountry
        )
        let query = filterBar.searchField.stringValue.trimmingCharacters(in: .whitespaces)
        flatMode = !query.isEmpty || selectedCountry != nil
        rebuildItems()
        resultLabel.stringValue = "\(filteredIndices.count) cities"
        outlineView.reloadData()
        expandRememberedGroups()
        restoreSelectedRow()
    }

    /// Grouped mode keeps one row per country: countries with several cities
    /// become expandable groups (capital first), single-city countries are the
    /// city row itself. Group membership follows the manifest order sorted by
    /// country so the list is stable and alphabetical.
    private func rebuildItems() {
        guard !flatMode else {
            topLevelItems = filteredIndices.map { .city($0) }
            groupChildren = [:]
            return
        }
        var indicesByCountry: [String: [Int]] = [:]
        for index in filteredIndices {
            indicesByCountry[selection.cities[index].country, default: []].append(index)
        }
        var items: [PickerItem] = []
        var children: [String: [Int]] = [:]
        for country in indicesByCountry.keys.sorted() {
            guard var members = indicesByCountry[country] else { continue }
            members.sort { lhs, rhs in
                let lhsCity = selection.cities[lhs]
                let rhsCity = selection.cities[rhs]
                if lhsCity.isCapital != rhsCity.isCapital {
                    return lhsCity.isCapital
                }
                return lhsCity.capital.localizedCaseInsensitiveCompare(rhsCity.capital)
                    == .orderedAscending
            }
            if members.count == 1, let only = members.first {
                items.append(.city(only))
            } else {
                items.append(.group(country))
                children[country] = members
            }
        }
        topLevelItems = items
        groupChildren = children
    }

    private func expandRememberedGroups() {
        for item in topLevelItems {
            guard case let .group(country) = item,
                  expandedCountries.contains(country) else { continue }
            outlineView.expandItem(item)
        }
    }

    private func configureWindow() {
        filterBar.onSearchChanged = { [weak self] in self?.reloadData() }
        filterBar.onContinentChanged = { [weak self] in self?.continentChanged() }
        filterBar.onRegionChanged = { [weak self] in self?.regionChanged() }
        filterBar.onCountryChanged = { [weak self] in self?.countryChanged() }

        let scrollView = NSScrollView()
        scrollView.hasVerticalScroller = true
        scrollView.borderType = .bezelBorder
        scrollView.documentView = outlineView
        configureOutlineView()

        resultLabel.font = .systemFont(ofSize: 11)
        resultLabel.textColor = .secondaryLabelColor
        resultLabel.alignment = .right

        let content = NSStackView(views: [filterBar, scrollView, resultLabel])
        content.orientation = .vertical
        content.spacing = 10
        content.edgeInsets = NSEdgeInsets(top: 14, left: 14, bottom: 12, right: 14)
        content.translatesAutoresizingMaskIntoConstraints = false
        scrollView.heightAnchor.constraint(greaterThanOrEqualToConstant: 300).isActive = true

        let container = NSView()
        container.addSubview(content)
        NSLayoutConstraint.activate([
            content.leadingAnchor.constraint(equalTo: container.leadingAnchor),
            content.trailingAnchor.constraint(equalTo: container.trailingAnchor),
            content.topAnchor.constraint(equalTo: container.topAnchor),
            content.bottomAnchor.constraint(equalTo: container.bottomAnchor),
        ])
        window?.contentView = container
    }

    private func configureOutlineView() {
        let column = NSTableColumn(identifier: NSUserInterfaceItemIdentifier("city"))
        column.width = 720
        column.minWidth = 420
        outlineView.addTableColumn(column)
        outlineView.outlineTableColumn = column
        outlineView.columnAutoresizingStyle = .lastColumnOnlyAutoresizingStyle
        outlineView.headerView = nil
        outlineView.rowHeight = 38
        outlineView.intercellSpacing = NSSize(width: 0, height: 3)
        outlineView.usesAlternatingRowBackgroundColors = true
        outlineView.indentationPerLevel = 18
        outlineView.dataSource = self
        outlineView.delegate = self
        outlineView.target = self
        outlineView.doubleAction = #selector(closeAfterSelection)
    }

    private func reconcileFilterOptions() {
        let regions = CityPickerFilter.regions(
            cities: selection.cities,
            continent: selection.selectedContinent
        )
        if let selectedRegion, !regions.contains(selectedRegion) {
            self.selectedRegion = nil
        }

        let countries = CityPickerFilter.countries(
            cities: selection.cities,
            continent: selection.selectedContinent,
            region: selectedRegion
        )
        if let selectedCountry, !countries.contains(selectedCountry) {
            self.selectedCountry = nil
        }

        filterBar.syncContinent(
            selection.selectedContinent,
            continents: selection.availableContinents
        )
        filterBar.setRegions(regions, selected: selectedRegion)
        filterBar.setCountries(countries, selected: selectedCountry)
    }

    private func restoreSelectedRow() {
        let item = PickerItem.city(selection.selectedIndex)
        var row = outlineView.row(forItem: item)
        if row < 0, !flatMode {
            for (country, members) in groupChildren where members.contains(selection.selectedIndex) {
                outlineView.expandItem(PickerItem.group(country))
                expandedCountries.insert(country)
                row = outlineView.row(forItem: item)
                break
            }
        }
        syncingSelection = true
        if row >= 0 {
            outlineView.selectRowIndexes(IndexSet(integer: row), byExtendingSelection: false)
            outlineView.scrollRowToVisible(row)
        } else {
            outlineView.deselectAll(nil)
        }
        syncingSelection = false
    }

    private func popupValue(index: Int, values: [String]) -> String? {
        guard index > 0, values.indices.contains(index - 1) else { return nil }
        return values[index - 1]
    }

    private func continentChanged() {
        let continent = popupValue(
            index: filterBar.continentPopup.indexOfSelectedItem,
            values: selection.availableContinents
        )
        selection.selectContinent(continent)
        reloadData()
    }

    private func regionChanged() {
        selectedRegion = popupValue(
            index: filterBar.regionPopup.indexOfSelectedItem,
            values: CityPickerFilter.regions(
                cities: selection.cities,
                continent: selection.selectedContinent
            )
        )
        reloadData()
    }

    private func countryChanged() {
        selectedCountry = popupValue(
            index: filterBar.countryPopup.indexOfSelectedItem,
            values: CityPickerFilter.countries(
                cities: selection.cities,
                continent: selection.selectedContinent,
                region: selectedRegion
            )
        )
        reloadData()
    }

    @objc private func closeAfterSelection() {
        window?.close()
    }

    private func renderCityCell(cityIndex: Int) -> NSView? {
        guard selection.cities.indices.contains(cityIndex) else { return nil }
        let city = selection.cities[cityIndex]
        let cell = outlineView.makeView(
            withIdentifier: Self.cellIdentifier,
            owner: self
        ) as? CityPickerTableCellView ?? CityPickerTableCellView.make(
            identifier: Self.cellIdentifier
        )
        if let pinnedCities {
            cell.render(
                city: city,
                image: cityStore.image(for: city),
                isPinned: pinnedCities.isPinned(city),
                canPin: !pinnedCities.isFull
            ) { [weak self, weak pinnedCities] in
                pinnedCities?.toggle(city)
                self?.reloadData()
            }
        } else {
            cell.render(city: city, image: cityStore.image(for: city))
        }
        return cell
    }

    private func renderGroupCell(country: String) -> NSView? {
        let cell = outlineView.makeView(
            withIdentifier: Self.groupIdentifier,
            owner: self
        ) as? NSTableCellView ?? {
            let created = NSTableCellView()
            let text = NSTextField(labelWithString: "")
            text.translatesAutoresizingMaskIntoConstraints = false
            created.addSubview(text)
            created.textField = text
            NSLayoutConstraint.activate([
                text.leadingAnchor.constraint(equalTo: created.leadingAnchor, constant: 8),
                text.trailingAnchor.constraint(equalTo: created.trailingAnchor, constant: -8),
                text.centerYAnchor.constraint(equalTo: created.centerYAnchor),
            ])
            created.identifier = Self.groupIdentifier
            return created
        }()
        let count = groupChildren[country]?.count ?? 0
        cell.textField?.stringValue = "\(country) — \(count) cities"
        cell.textField?.font = .systemFont(ofSize: 13, weight: .semibold)
        return cell
    }
}

extension CityPickerWindowController: NSOutlineViewDataSource, NSOutlineViewDelegate {
    public func outlineView(_: NSOutlineView, numberOfChildrenOfItem item: Any?) -> Int {
        guard let item else { return topLevelItems.count }
        guard case let .group(country) = item as? PickerItem else { return 0 }
        return groupChildren[country]?.count ?? 0
    }

    public func outlineView(_: NSOutlineView, child index: Int, ofItem item: Any?) -> Any {
        guard let item else { return topLevelItems[index] }
        guard case let .group(country) = item as? PickerItem,
              let members = groupChildren[country]
        else { return PickerItem.city(-1) }
        return PickerItem.city(members[index])
    }

    public func outlineView(_: NSOutlineView, isItemExpandable item: Any) -> Bool {
        guard case let .group(country) = item as? PickerItem else { return false }
        return (groupChildren[country]?.count ?? 0) > 0
    }

    public func outlineView(_: NSOutlineView, viewFor _: NSTableColumn?, item: Any) -> NSView? {
        switch item as? PickerItem {
        case let .city(index):
            return renderCityCell(cityIndex: index)
        case let .group(country):
            return renderGroupCell(country: country)
        case nil:
            return nil
        }
    }

    public func outlineView(_: NSOutlineView, shouldSelectItem item: Any) -> Bool {
        if case .group = item as? PickerItem { return false }
        return true
    }

    public func outlineViewSelectionDidChange(_: Notification) {
        guard !syncingSelection else { return }
        let row = outlineView.selectedRow
        guard row >= 0, let item = outlineView.item(atRow: row) as? PickerItem else { return }
        if case let .city(index) = item, index >= 0 {
            onSelectCity?(index)
        }
    }

    public func outlineViewItemDidExpand(_ notification: Notification) {
        if case let .group(country) = notification.userInfo?["NSObject"] as? PickerItem {
            expandedCountries.insert(country)
        }
    }

    public func outlineViewItemDidCollapse(_ notification: Notification) {
        if case let .group(country) = notification.userInfo?["NSObject"] as? PickerItem {
            expandedCountries.remove(country)
        }
    }

    /// Test seams — internal, exercised through @testable import.
    var testFilteredCount: Int { filteredIndices.count }
    var testResultText: String { resultLabel.stringValue }
    var testTopLevelCount: Int { topLevelItems.count }

    func testExpandCountry(_ country: String) {
        outlineView.expandItem(PickerItem.group(country))
    }

    var testFlatMode: Bool { flatMode }

    func setTestQuery(_ query: String) {
        filterBar.searchField.stringValue = query
        reloadData()
    }

    func setTestFilters(region: String?, country: String?) {
        selectedRegion = region
        selectedCountry = country
        reloadData()
    }
}
