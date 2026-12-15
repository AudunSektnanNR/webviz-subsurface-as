from __future__ import (  # Change to import Self from typing if we update to Python >3.11
    annotations,
)

import logging
import warnings
from enum import Enum
from typing import Collection, Dict, List, Optional, TypedDict

from webviz_subsurface._utils.enum_shim import StrEnum

LOGGER = logging.getLogger(__name__)


class MapAttribute(StrEnum):
    MIGRATION_TIME_SGAS = "Migration time (SGAS)"
    MIGRATION_TIME_AMFG = "Migration time (AMFG)"
    MIGRATION_TIME_AMFS = "Migration time (AMFS)"
    MIGRATION_TIME_XMFS = "Migration time (XMFS)"
    MIGRATION_TIME_YMFS = "Migration time (YMFS)"
    MIGRATION_TIME_XMF2 = "Migration time (XMF2)"
    MIGRATION_TIME_YMF2 = "Migration time (YMF2)"
    MIGRATION_TIME_AMF2 = "Migration time (AMF2)"
    MIGRATION_TIME_MASS = "Migration time (MASS)"
    MAX_SGAS = "Maximum SGAS"
    MAX_AMFG = "Maximum AMFG"
    MAX_AMFS = "Maximum AMFS"
    MAX_XMFS = "Maximum XMFS"
    MAX_YMFS = "Maximum YMFS"
    MAX_XMF2 = "Maximum XMF2"
    MAX_YMF2 = "Maximum YMF2"
    MAX_AMF2 = "Maximum AMF2"
    MAX_SGSTRAND = "Maximum SGSTRAND"
    MAX_SGTRH = "Maximum SGTRH"
    SGAS_PLUME = "Plume (SGAS)"
    AMFG_PLUME = "Plume (AMFG)"
    XMF2_PLUME = "Plume (XMF2)"
    SGSTRAND_PLUME = "Plume (SGSTRAND)"
    SGTRH_PLUME = "Plume (SGTRH)"
    MASS = "Mass"
    DISSOLVED_WATER = "Dissolved mass in water phase"
    DISSOLVED_OIL = "Dissolved mass in oil phase"
    FREE = "Free gas mass"
    FREE_GAS = "Free gas phase mass"
    TRAPPED_GAS = "Trapped gas phase mass"
    FREE_3PHASES = "Mixed mass in gas phase"
    FREE_GAS_3PHASES = "Mixed mass in free gas phase"
    TRAPPED_GAS_3PHASES = "Mixed mass in trapped gas phase"


class MapGroup(StrEnum):
    MIGRATION_TIME_SGAS = "SGAS"
    MIGRATION_TIME_AMFG = "AMFG"
    MIGRATION_TIME_AMFS = "AMFS"
    MIGRATION_TIME_XMFS = "XMFS"
    MIGRATION_TIME_YMFS = "YMFS"
    MIGRATION_TIME_XMF2 = "XMF2"
    MIGRATION_TIME_YMF2 = "YMF2"
    MIGRATION_TIME_AMF2 = "AMF2"
    MIGRATION_TIME_MASS = "CO2 MASS"
    MAX_SGAS = "SGAS"
    MAX_AMFG = "AMFG"
    MAX_AMFS = "AMFS"
    MAX_XMFS = "XMFS"
    MAX_YMFS = "YMFS"
    MAX_XMF2 = "XMF2"
    MAX_YMF2 = "YMF2"
    MAX_AMF2 = "AMF2"
    MAX_SGSTRAND = "SGSTRAND"
    MAX_SGTRH = "SGTRH"
    SGAS_PLUME = "SGAS"
    AMFG_PLUME = "AMFG"
    XMF2_PLUME = "XMF2"
    SGSTRAND_PLUME = "SGSTRAND"
    SGTRH_PLUME = "SGTRH"
    MASS = "CO2 MASS"
    DISSOLVED_WATER = "CO2 MASS"
    DISSOLVED_OIL = "CO2 MASS"
    FREE = "CO2 MASS"
    FREE_GAS = "CO2 MASS"
    TRAPPED_GAS = "CO2 MASS"
    FREE_3PHASES = "CO2 MASS"
    FREE_GAS_3PHASES = "CO2 MASS"
    TRAPPED_GAS_3PHASES = "CO2 MASS"


class MapGroupLabel(StrEnum):
    """Headings of the property menu, in the order they are shown"""

    GAS = "CO2 in gas phase"
    WATER = "CO2 dissolved in water"
    OIL = "CO2 dissolved in oil"
    TRAPPED_GAS = "Trapped gas phase"
    MASS = "CO2 mass"
    NOT_CO2 = "Not CO2-specific"


map_group_labels = {
    "SGAS": MapGroupLabel.GAS,
    "AMFG": MapGroupLabel.WATER,
    "AMFS": MapGroupLabel.WATER,
    "AMF2": MapGroupLabel.WATER,
    "XMFS": MapGroupLabel.OIL,
    "YMFS": MapGroupLabel.GAS,
    "YMF2": MapGroupLabel.GAS,
    "XMF2": MapGroupLabel.WATER,
    "SGSTRAND": MapGroupLabel.TRAPPED_GAS,
    "SGTRH": MapGroupLabel.TRAPPED_GAS,
    "CO2 MASS": MapGroupLabel.MASS,
}

# Maps of these properties are only made by ccs-scripts for depleted fields
DEPLETED_FIELD_GROUPS = ("YMFS", "AMFS", "XMFS", "YMF2")


def map_group_label(group: str, groups: Collection[str]) -> MapGroupLabel:
    """
    Heading of a map group in the property menu, given all the map groups. ccs-scripts
    makes maps of all the CO2 proxies of a case, so the set of maps tells what a
    property is: with maps of the CO2 in the gas phase (YMF), the case is a depleted
    field, where SGAS (and AMFG in Cirrus) is not CO2. XMF2 is the CO2 in the oil
    phase when there are AMF2 maps, and in the water phase when there are not.
    """
    depleted = any(g in DEPLETED_FIELD_GROUPS for g in groups)
    if group in ("SGAS", "AMFG") and depleted:
        return MapGroupLabel.NOT_CO2
    if group == "XMF2" and "AMF2" in groups:
        return MapGroupLabel.OIL
    return map_group_labels[group]


class MapType(StrEnum):
    MIGRATION_TIME_SGAS = "MIGRATION_TIME"
    MIGRATION_TIME_AMFG = "MIGRATION_TIME"
    MIGRATION_TIME_AMFS = "MIGRATION_TIME"
    MIGRATION_TIME_YMFS = "MIGRATION_TIME"
    MIGRATION_TIME_XMFS = "MIGRATION_TIME"
    MIGRATION_TIME_XMF2 = "MIGRATION_TIME"
    MIGRATION_TIME_YMF2 = "MIGRATION_TIME"
    MIGRATION_TIME_AMF2 = "MIGRATION_TIME"
    MIGRATION_TIME_MASS = "MIGRATION_TIME"
    MAX_SGAS = "MAX"
    MAX_AMFG = "MAX"
    MAX_AMFS = "MAX"
    MAX_XMFS = "MAX"
    MAX_YMFS = "MAX"
    MAX_XMF2 = "MAX"
    MAX_YMF2 = "MAX"
    MAX_AMF2 = "MAX"
    MAX_SGSTRAND = "MAX"
    MAX_SGTRH = "MAX"
    SGAS_PLUME = "PLUME"
    AMFG_PLUME = "PLUME"
    XMF2_PLUME = "PLUME"
    SGSTRAND_PLUME = "PLUME"
    SGTRH_PLUME = "PLUME"
    MASS = "MASS"
    DISSOLVED_WATER = "MASS"
    DISSOLVED_OIL = "MASS"
    FREE = "MASS"
    FREE_GAS = "MASS"
    TRAPPED_GAS = "MASS"
    FREE_3PHASES = "MASS"
    FREE_GAS_3PHASES = "MASS"
    TRAPPED_GAS_3PHASES = "MASS"


class MapNamingConvention(StrEnum):
    MIGRATION_TIME_SGAS = "migrationtime_sgas"
    MIGRATION_TIME_AMFG = "migrationtime_amfg"
    MIGRATION_TIME_AMFS = "migrationtime_amfs"
    MIGRATION_TIME_XMFS = "migrationtime_xmfs"
    MIGRATION_TIME_YMFS = "migrationtime_ymfs"
    MIGRATION_TIME_XMF2 = "migrationtime_xmf2"
    MIGRATION_TIME_YMF2 = "migrationtime_ymf2"
    MIGRATION_TIME_AMF2 = "migrationtime_amf2"
    MIGRATION_TIME_MASS = "migrationtime_co2_mass_total"
    MAX_SGAS = "max_sgas"
    MAX_AMFG = "max_amfg"
    MAX_AMFS = "max_amfs"
    MAX_XMFS = "max_xmfs"
    MAX_YMFS = "max_ymfs"
    MAX_XMF2 = "max_xmf2"
    MAX_YMF2 = "max_ymf2"
    MAX_AMF2 = "max_amf2"
    MAX_SGSTRAND = "max_sgstrand"
    MAX_SGTRH = "max_sgtrh"
    MASS = "co2_mass_total"
    DISSOLVED_WATER = "co2_mass_dissolved_water_phase"
    DISSOLVED_OIL = "co2_mass_dissolved_oil_phase"
    FREE = "co2_mass_gas_phase"
    FREE_GAS = "co2_mass_free_gas_phase"
    TRAPPED_GAS = "co2_mass_trapped_gas_phase"
    FREE_3PHASES = "co2_mass_gas_phase"
    FREE_GAS_3PHASES = "co2_mass_free_gas_phase"
    TRAPPED_GAS_3PHASES = "co2_mass_trapped_gas_phase"


class PhasesScenario(Enum):
    """
    Which scenario is CO2 amounts calculated in
    """

    TWO_PHASES = 0
    THREE_PHASES = 1


class FilteredMapAttribute:
    def __init__(self, mapping: Dict):
        self.mapping = mapping
        map_types = {
            key: MapType[key].value
            for key in MapAttribute.__members__
            if MapAttribute[key].value in self.mapping
        }
        map_groups = {
            key: MapGroup[key].value
            for key in MapAttribute.__members__
            if MapAttribute[key].value in self.mapping
        }
        map_attrs_with_plume = [
            map_groups[key] for key, value in map_types.items() if value == "MAX"
        ]
        plume_request = {
            f"Plume ({item})": f"{item.lower()}_plume" for item in map_attrs_with_plume
        }
        self.mapping.update(plume_request)
        self.filtered_values = self.filter_map_attribute()

    def filter_map_attribute(self) -> Dict:
        return {
            MapAttribute[key]: self.mapping[MapAttribute[key].value]
            for key in MapAttribute.__members__
            if MapAttribute[key].value in self.mapping
        }

    def __getitem__(self, key: MapAttribute) -> MapAttribute:
        if isinstance(key, MapAttribute):
            return self.filtered_values[key]
        raise KeyError(f"Key must be a MapAttribute, " f"got {type(key)} instead.")

    @property
    def values(self) -> Dict:
        return self.filtered_values


class Co2MassScale(StrEnum):
    NORMALIZE = "Fraction"
    KG = "kg"
    TONS = "tons"
    MTONS = "M tons"


class Co2VolumeScale(StrEnum):
    NORMALIZE = "Fraction"
    BILLION_CUBIC_METERS = "Cubic kms"
    CUBIC_METERS = "Cubic meters"


class GraphSource(StrEnum):
    UNSMRY = "UNSMRY"
    CONTAINMENT_MASS = "Containment Data (mass)"
    CONTAINMENT_ACTUAL_VOLUME = "Containment Data (volume, actual)"


class LayoutLabels(StrEnum):
    """Text labels used in layout components"""

    SHOW_FAULTPOLYGONS = "Show fault polygons"
    SHOW_CONTAINMENT_POLYGON = "Show containment polygon"
    SHOW_NOGO_POLYGON = "Show no-go polygon"
    SHOW_POLYGONS_AS_OUTLINES = "Show polygons as outlines"
    SHOW_WELLS = "Show wells"
    WELL_FILTER = "Well filter"
    OVERLAY_FILTER = "Manage map overlays"
    FEEDBACK = "User feedback"
    VISUALIZATION_THRESHOLDS = "Manage display thresholds"
    ALL_REAL = "Select all"


# pylint: disable=too-few-public-methods
class LayoutStyle:
    """CSS styling"""

    OVERLAY_BUTTON = {
        "marginTop": "5px",
        "width": "100%",
        "height": "30px",
        "line-height": "30px",
        "background-color": "lightgrey",
    }

    ALL_REAL_BUTTON = {
        "width": "135px",
        "padding": "0",
        "height": "25px",
        "line-height": "25px",
        "background-color": "lightgrey",
    }

    FEEDBACK_BUTTON = {
        "marginTop": "25px",
        "width": "100%",
        "height": "30px",
        "line-height": "30px",
        "background-color": "lightgrey",
    }

    THRESHOLDS_BUTTON = {
        "marginTop": "5px",
        "width": "100%",
        "height": "30px",
        "line-height": "30px",
        "padding": "0",
        "background-color": "lightgrey",
    }


class MenuOptions(TypedDict):
    zones: List[str]
    regions: List[str]
    phases: List[str]
    plume_groups: List[str]
    dates: List[str]


DISSOLVED_CO2_MAX_ATTRIBUTES = (
    MapAttribute.MAX_AMFG,
    MapAttribute.MAX_AMFS,
    MapAttribute.MAX_AMF2,
    MapAttribute.MAX_XMF2,
    MapAttribute.MAX_XMFS,
)


class MapThresholds:
    def __init__(self, mapping: FilteredMapAttribute):
        self.standard_thresholds = {
            MapAttribute[key.name].value: 0.0
            for key in mapping.filtered_values.keys()
            if MapType[MapAttribute[key.name].name].value
            not in ["PLUME", "MIGRATION_TIME"]
        }
        # Same as the default lower threshold of ccs-scripts for dissolved CO2
        for attribute in DISSOLVED_CO2_MAX_ATTRIBUTES:
            if attribute in self.standard_thresholds:
                self.standard_thresholds[attribute] = 0.0005


class BoundarySettings(TypedDict):
    polygon_file_pattern: str
    attribute: str
    hazardous_name: str  # Keep for backward compatibility
    nogo_name: str
    containment_name: str


class IgnoreHazardousPolyWarning(logging.Filter):
    def filter(self, record: logging.LogRecord) -> bool:
        haz_poly = (
            "hazardous" in record.getMessage() or "invalid" in record.getMessage()
        ) and "SimulatedPolygonsAddress" in record.getMessage()
        return not haz_poly


def deactivate_polygon_warnings() -> None:
    logger1 = logging.getLogger(
        "webviz_subsurface._providers.ensemble_polygon_provider._provider_impl_file"
    )
    logger1.addFilter(IgnoreHazardousPolyWarning())


def check_hazardous_polygon(boundary_settings: Optional[BoundarySettings]) -> None:
    if boundary_settings is not None and "hazardous_name" in boundary_settings:
        warning_txt = (
            "In config file: 'hazardous_name' under 'boundary_settings' is deprecated and will be "
            "removed in future versions. Use 'nogo_name' instead."
        )
        warnings.warn(
            warning_txt,
            DeprecationWarning,
        )
        LOGGER.warning(warning_txt)
        # Only use nogo polygon if both are specified
        if "nogo_name" in boundary_settings:
            boundary_settings["hazardous_name"] = "invalid"
