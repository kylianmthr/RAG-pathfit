import fire

from src.ingestion import Ingestion


class CLI:
    def ingest(self, path: str = "data/france-latest.osm.pbf") -> None:
        ingestion = Ingestion()
        ingestion.osm_to_geojson(path)


if __name__ == "__main__":
    fire.Fire(CLI)
