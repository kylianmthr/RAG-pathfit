from pyrosm import OSM, get_data


class Ingestion:
    def osm_to_geojson(self, path: str) -> None:
        osm = OSM(path)
        hiking_routes = osm.get_data_by_custom_criteria(
            custom_filter={"route": ["hiking", "foot", "walking"]}
        )
        if not hiking_routes.empty:
            hiking_routes.to_file("randos_france.geojson", driver="GeoJSON")
            print(f"[INFO] {len(hiking_routes)} routes found")
        else:
            raise ValueError("No routes found")
