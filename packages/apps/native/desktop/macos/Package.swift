// swift-tools-version: 6.0
import PackageDescription

let package = Package(
    name: "AwesomeCities",
    platforms: [.macOS(.v13)],
    products: [
        .executable(name: "AwesomeCities", targets: ["AwesomeCities"]),
        .library(name: "AwesomeCitiesCore", targets: ["AwesomeCitiesCore"]),
    ],
    targets: [
        .target(
            name: "AwesomeCitiesCore",
            path: "Sources/AwesomeCitiesCore"
        ),
        .executableTarget(
            name: "AwesomeCities",
            dependencies: ["AwesomeCitiesCore"],
            path: "Sources/AwesomeCities"
        ),
        .testTarget(
            name: "AwesomeCitiesCoreTests",
            dependencies: ["AwesomeCitiesCore"],
            path: "Tests/AwesomeCitiesCoreTests"
        ),
    ]
)
