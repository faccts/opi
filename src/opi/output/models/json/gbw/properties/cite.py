from typing import Any

from pydantic import RootModel, SerializerFunctionWrapHandler, model_serializer

from opi.output.models.json.gbw.properties.paper import Paper


class Cite(RootModel[dict[str, Paper]]):
    """
    This class contains the papers that are necessary to cite, keyed by their ORCA reference key.

    The reference keys (e.g. "RN237" for the ORCA paper) are not stable and change between ORCA
    versions, hence they are stored as a mapping instead of fixed attributes. When the JSON is
    loaded, the keys are lower-cased (e.g. "rn237").

    Attributes
    ----------
    root: dict[str, Paper]
        Mapping of the lower-cased reference key to the paper.
    """

    @model_serializer(mode="wrap")
    def _serialize_upper_case_keys(self, handler: SerializerFunctionWrapHandler) -> Any:
        """Restore the upper-case reference keys of ORCA when serializing."""
        data = handler(self)
        if isinstance(data, dict):
            return {str(key).upper(): value for key, value in data.items()}
        return data

    def __getitem__(self, key: str) -> Paper:
        return self.root[key.lower()]

    @property
    def papers(self) -> list[Paper]:
        """All papers that are necessary to cite."""
        return list(self.root.values())
