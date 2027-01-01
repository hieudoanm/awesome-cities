import AppKit

/// Separate searchable city picker. The table applies local search text plus
/// cascading continent, region, and country filters; choosing a row updates
/// the global selection.
@MainActor
public final class CityPickerWindowController: NSWindowController {
    private static let cellIdentifier = NSUserInterfaceItemIdentifier("city-picker-cell")

    public var onSelectCity: ((Int) -> Void)?
    public var pinnedCities: PinnedCities?

    private let cityStore: CityStore
    private let selection: CitySelectionController
    private lazy var filterBar = CityPickerFilterBarView(
        continents: selection.availableContinents
    )
    private let resultLabel = NSTextField(labelWithString: "")
    private let tableView = NSTableView()
    private var filteredIndices: [Int] = []
    private var syncingSelection = false
    private var selectedRegion: String?
    private var selectedCountry: String?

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
        resultLabel.stringValue = "\(filteredIndices.count) cities"
        tableView.reloadData()
        restoreSelectedRow()
    }

    private func configureWindow() {
        filterBar.onSearchChanged = { [weak self] in self?.reloadData() }
        filterBar.onContinentChanged = { [weak self] in self?.continentChanged() }
        filterBar.onRegionChanged = { [weak self] in self?.regionChanged() }
        filterBar.onCountryChanged = { [weak self] in self?.countryChanged() }

        let scrollView = NSScrollView()
        scrollView.hasVerticalScroller = true
        scrollView.borderType = .bezelBorder
        scrollView.documentView = tableView
        configureTableView()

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

    private func configureTableView() {
        let column = NSTableColumn(identifier: NSUserInterfaceItemIdentifier("city"))
        column.width = 720
        column.minWidth = 420
        tableView.addTableColumn(column)
        tableView.columnAutoresizingStyle = .lastColumnOnlyAutoresizingStyle
        tableView.headerView = nil
        tableView.rowHeight = 38
        tableView.intercellSpacing = NSSize(width: 0, height: 3)
        tableView.usesAlternatingRowBackgroundColors = true
        tableView.dataSource = self
        tableView.delegate = self
        tableView.target = self
        tableView.doubleAction = #selector(closeAfterSelection)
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
        guard let row = filteredIndices.firstIndex(of: selection.selectedIndex) else {
            syncingSelection = true
            tableView.deselectAll(nil)
            syncingSelection = false
            return
        }
        syncingSelection = true
        tableView.selectRowIndexes(IndexSet(integer: row), byExtendingSelection: false)
        tableView.scrollRowToVisible(row)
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
}

extension CityPickerWindowController: NSTableViewDataSource, NSTableViewDelegate {
    public func numberOfRows(in _: NSTableView) -> Int {
        filteredIndices.count
    }

    public func tableView(
        _ tableView: NSTableView,
        viewFor _: NSTableColumn?,
        row: Int
    ) -> NSView? {
        guard filteredIndices.indices.contains(row) else { return nil }
        let city = selection.cities[filteredIndices[row]]
        let cell = tableView.makeView(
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

    public func tableViewSelectionDidChange(_: Notification) {
        guard !syncingSelection,
              filteredIndices.indices.contains(tableView.selectedRow)
        else { return }
        onSelectCity?(filteredIndices[tableView.selectedRow])
    }

    /// Test seams — internal, exercised through @testable import.
    var testFilteredCount: Int { filteredIndices.count }
    var testResultText: String { resultLabel.stringValue }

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
