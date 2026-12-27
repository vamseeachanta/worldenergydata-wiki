"""Dataset pages under wiki/<domain>/ are built and linked (issue #10)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_pages

REQUIRED = {"title", "tags", "added", "last_updated", "domain", "source_authority", "visibility",
            "license", "contribution_status", "last_license_check", "sources"}
DATASET_PAGES = sorted(p for p in (ROOT / "wiki").glob("*/*.md") if p.name != "index.md")


def test_bsee_production_page_is_published():
    assert build_pages.published_pages()["bsee-production.html"] == ROOT / "wiki/bsee/production.md"


def test_dataset_page_links_rewrite_to_built_names():
    assert build_pages._md_link_rewrite("../bsee/production.md") == "bsee-production.html"
    assert build_pages._md_link_rewrite("wiki/bsee/production.md#columns") == "bsee-production.html#columns"
    assert build_pages._md_link_rewrite("../mms/index.md") == "mms.html"


def test_dataset_pages_carry_the_page_contract():
    assert DATASET_PAGES
    for page in DATASET_PAGES:
        meta, _ = build_pages.split_frontmatter(page.read_text(encoding="utf-8"))
        assert REQUIRED <= set(meta), f"{page}: missing {REQUIRED - set(meta)}"
        assert meta["domain"] == page.parent.name
        assert meta["visibility"] == "public-federal-data"


def test_build_writes_dataset_pages_with_disclosures(tmp_path):
    build_pages.build(tmp_path)
    html = (tmp_path / "bsee-production.html").read_text(encoding="utf-8")
    assert 'class="badges"' in html and 'class="data-limits"' in html
    assert 'href="bsee-production.html"' in (tmp_path / "bsee.html").read_text(encoding="utf-8")


def test_bsee_platform_structures_page_is_published_and_linked(tmp_path):
    assert (build_pages.published_pages()["bsee-platform-structures.html"]
            == ROOT / "wiki/bsee/platform-structures.md")
    build_pages.build(tmp_path)
    html = (tmp_path / "bsee-platform-structures.html").read_text(encoding="utf-8")
    assert 'class="badges"' in html and 'class="data-limits"' in html
    assert 'href="bsee-platform-structures.html"' in (tmp_path / "bsee.html").read_text(encoding="utf-8")


def test_bsee_pipelines_page_is_published_and_linked(tmp_path):
    assert build_pages.published_pages()["bsee-pipelines.html"] == ROOT / "wiki/bsee/pipelines.md"
    build_pages.build(tmp_path)
    html = (tmp_path / "bsee-pipelines.html").read_text(encoding="utf-8")
    assert 'class="badges"' in html and 'class="data-limits"' in html
    assert "mv_pipeperm_segments" in html and "mv_pipelinelocation" in html
    assert 'href="bsee-pipelines.html"' in (tmp_path / "bsee.html").read_text(encoding="utf-8")


def test_usgs_earthquake_events_page_is_published_and_linked(tmp_path):
    assert build_pages.published_pages()["usgs-earthquake-events.html"] == ROOT / "wiki/usgs/earthquake-events.md"
    build_pages.build(tmp_path)
    html = (tmp_path / "usgs-earthquake-events.html").read_text(encoding="utf-8")
    assert 'class="badges"' in html and 'class="data-limits"' in html
    assert "fdsnws/event/1" in html and "query_radius" in html
    assert 'href="usgs-earthquake-events.html"' in (tmp_path / "usgs.html").read_text(encoding="utf-8")


def test_bsee_permitted_structures_page_is_published_and_linked(tmp_path):
    assert build_pages.published_pages()["bsee-permitted-structures.html"] == ROOT / "wiki/bsee/permitted-structures.md"
    build_pages.build(tmp_path)
    html = (tmp_path / "bsee-permitted-structures.html").read_text(encoding="utf-8")
    assert 'class="badges"' in html and 'class="data-limits"' in html
    assert "mv_perm_platforms" in html and "mv_subsea_boreholes" in html
    assert 'href="bsee-permitted-structures.html"' in (tmp_path / "bsee.html").read_text(encoding="utf-8")


def test_bsee_incidents_page_is_published_and_linked(tmp_path):
    assert build_pages.published_pages()["bsee-incidents.html"] == ROOT / "wiki/bsee/incidents.md"
    build_pages.build(tmp_path)
    html = (tmp_path / "bsee-incidents.html").read_text(encoding="utf-8")
    assert 'class="badges"' in html and 'class="data-limits"' in html
    assert "mv_acc_investigations" in html and "mv_incs_by_oper" in html
    assert 'href="bsee-incidents.html"' in (tmp_path / "bsee.html").read_text(encoding="utf-8")


def test_bsee_deepwater_qualified_fields_page_is_published_and_linked(tmp_path):
    assert (build_pages.published_pages()["bsee-deepwater-qualified-fields.html"]
            == ROOT / "wiki/bsee/deepwater-qualified-fields.md")
    build_pages.build(tmp_path)
    html = (tmp_path / "bsee-deepwater-qualified-fields.html").read_text(encoding="utf-8")
    assert 'class="badges"' in html and 'class="data-limits"' in html
    assert "mv_deep_water_field_leases" in html and "FLD_AVG_WTR_DPTH" in html
    assert 'href="bsee-deepwater-qualified-fields.html"' in (tmp_path / "bsee.html").read_text(encoding="utf-8")


def test_noaa_ndbc_standard_meteorological_page_is_published_and_linked(tmp_path):
    page = ROOT / "wiki/noaa/ndbc-standard-meteorological.md"
    assert build_pages.published_pages()["noaa-ndbc-standard-meteorological.html"] == page
    meta, _ = build_pages.split_frontmatter(page.read_text(encoding="utf-8"))
    assert meta["contribution_status"] == "mixed_private_contributors"
    build_pages.build(tmp_path)
    html = (tmp_path / "noaa-ndbc-standard-meteorological.html").read_text(encoding="utf-8")
    assert 'class="badges"' in html and 'class="data-limits"' in html
    assert "WVHT" in html and "DPD" in html and "parse_standard_archive" in html
    assert 'href="noaa-ndbc-standard-meteorological.html"' in (tmp_path / "noaa.html").read_text(encoding="utf-8")


def test_noaa_coops_page_is_published_and_linked(tmp_path):
    page = ROOT / "wiki/noaa/coops-tides-and-currents.md"
    assert build_pages.published_pages()["noaa-coops-tides-and-currents.html"] == page
    build_pages.build(tmp_path)
    html = (tmp_path / "noaa-coops-tides-and-currents.html").read_text(encoding="utf-8")
    assert 'class="badges"' in html and 'class="data-limits"' in html
    assert "datagetter" in html and "COOPSClient" in html and "cm/s" in html
    assert 'href="noaa-coops-tides-and-currents.html"' in (tmp_path / "noaa.html").read_text(encoding="utf-8")


def test_noaa_ncei_coastal_relief_page_is_published_and_linked(tmp_path):
    page = ROOT / "wiki/noaa/ncei-coastal-relief-model.md"
    assert build_pages.published_pages()["noaa-ncei-coastal-relief-model.html"] == page
    build_pages.build(tmp_path)
    html = (tmp_path / "noaa-ncei-coastal-relief-model.html").read_text(encoding="utf-8")
    assert 'class="badges"' in html and 'class="data-limits"' in html
    assert "plan_crm_subset" in html and "max_cells" in html and "crm_vol3" in html
    assert 'href="noaa-ncei-coastal-relief-model.html"' in (tmp_path / "noaa.html").read_text(encoding="utf-8")


def test_usgs_3dep_elevation_page_is_published_and_linked(tmp_path):
    assert build_pages.published_pages()["usgs-3dep-elevation.html"] == ROOT / "wiki/usgs/3dep-elevation.md"
    build_pages.build(tmp_path)
    html = (tmp_path / "usgs-3dep-elevation.html").read_text(encoding="utf-8")
    assert 'class="badges"' in html and 'class="data-limits"' in html
    assert "fetch_dem" in html and "find_dem_tiles" in html and "download_dem_tile" in html
    assert 'href="usgs-3dep-elevation.html"' in (tmp_path / "usgs.html").read_text(encoding="utf-8")


def test_bsee_wells_page_is_published_and_linked(tmp_path):
    assert build_pages.published_pages()["bsee-wells.html"] == ROOT / "wiki/bsee/wells.md"
    build_pages.build(tmp_path)
    html = (tmp_path / "bsee-wells.html").read_text(encoding="utf-8")
    assert 'class="badges"' in html and 'class="data-limits"' in html
    assert "mv_boreholes_all" in html and "mv_war_main" in html
    assert "mv_eor_mainquery" in html and "mv_apm_main" in html and "mv_apd_main_all" in html
    assert 'href="bsee-wells.html"' in (tmp_path / "bsee.html").read_text(encoding="utf-8")


def test_readme_lists_every_published_page():
    """README's page list follows the wiki: every agency and dataset page is linked (issue #10)."""
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "one page per agency" not in readme
    for page in sorted((ROOT / "wiki").glob("*/*.md")):
        assert f"]({page.relative_to(ROOT).as_posix()})" in readme, f"README does not link {page}"


def test_mms_page_has_no_scaffold_wording():
    text = (ROOT / "wiki/mms/index.md").read_text(encoding="utf-8")
    assert "scaffolded" not in text


def test_bsee_wells_page_traces_the_eor_and_apm_readers():
    """The wells page names the library code that reads the EOR and APM tables (issue #10)."""
    text = (ROOT / "wiki/bsee/wells.md").read_text(encoding="utf-8")
    assert "was not traced" not in text
    # EOR: completion/intervention characterisation selects four members and checks their key fields.
    assert "completion_intervention.activity.read_archive" in text
    for field in ("SN_EOR", "EOR_OPERATION_CD", "BOREHOLE_STAT_DT", "SN_EOR_FK", "SN_EOR_WELL_COMP"):
        assert f"`{field}`" in text, field
    # APM: the jack-up release reads the rig view only.
    assert "scripts/bsee/build_jackup_activity.py" in text
    for field in ("RIG_ID_NUM", "RIG_NAME", "RIG_TYPE_CODE"):
        assert f"`{field}`" in text, field


def test_noaa_ndbc_page_states_publisher_units_and_definitions():
    """Units and definitions re-read from NDBC Measurement Descriptions and Units (issue #10)."""
    page = ROOT / "wiki/noaa/ndbc-standard-meteorological.md"
    text = page.read_text(encoding="utf-8")
    meta, body = build_pages.split_frontmatter(text)
    assert "https://www.ndbc.noaa.gov/faq/measdes.shtml" in meta["sources"]
    assert "units were not read" not in body
    assert "It was not read for this page" not in body
    # Publisher's units header row for the stdmet group, as printed on measdes.shtml.
    assert "degT m/s m/s m sec sec degT hPa degC degC degC nmi hPa ft" in body
    for phrase in ("highest one-third", "20-minute", "eight-minute", "Mean Lower Low Water",
                   "labeled BAR in Historical files", "not in Historical files", "UTC"):
        assert phrase in body, phrase


def test_noaa_ndbc_page_records_historical_header_variants():
    """Yearly stdmet headers differ by year; the positional parser's misreading is stated (issue #10)."""
    body = (ROOT / "wiki/noaa/ndbc-standard-meteorological.md").read_text(encoding="utf-8")
    assert "`YY MM DD hh WD WSPD GST WVHT DPD APD MWD BAR ATMP WTMP DEWP VIS`" in body
    assert "TIDE column as `ptdy`" in body
    assert "which is right for that file is not established" in body


def test_noaa_coops_page_states_publisher_units_fields_and_datums():
    """Units, response fields and datums re-read from the CO-OPS Data API pages (issue #10)."""
    meta, body = build_pages.split_frontmatter(
        (ROOT / "wiki/noaa/coops-tides-and-currents.md").read_text(encoding="utf-8"))
    assert "https://api.tidesandcurrents.noaa.gov/api/prod/responseHelp.html" in meta["sources"]
    assert "The publisher's API page was not read for this page" not in body
    assert "the API page was not reachable" not in body
    # Data API page, "Units": metric currents in cm/s, english currents in knots.
    for phrase in ("Currents data is in cm/s", "Currents data is in knots",
                   # Response Help, "Currents": b is the bin number, not a depth.
                   "Bin number", "Sigma", "Quality Assurance/Quality Control level",
                   # Data API page, "Datum" options the library does not accept.
                   "CRD", "IGLD", "LWD", "lst_ldt"):
        assert phrase in body, phrase


def test_noaa_coops_page_states_metadata_api_sensors_affiliations_and_bins():
    """Sensor IDs, affiliations and bins re-read from the CO-OPS Metadata API page (issue #10)."""
    meta, body = build_pages.split_frontmatter(
        (ROOT / "wiki/noaa/coops-tides-and-currents.md").read_text(encoding="utf-8"))
    assert "https://api.tidesandcurrents.noaa.gov/mdapi/prod/" in meta["sources"]
    # Superseded statements: the Metadata API page has now been read, and the
    # client copies affiliations into COOPSStation.metadata.
    assert "the Metadata API documentation was not read for this page" not in body
    assert "which the client keeps unread" not in body
    # Metadata API page, "Sensor": the field is sensorID, "an alphanumeric
    # designation for the sensor type"; the client looks for a `sensor` key.
    for phrase in ("`sensorID`", "An alphanumeric designation for the sensor type",
                   "`s.get(\"sensor\")`",
                   # "Station" fields: affiliations and portscode.
                   "A comma separated list of programs or partnerships",
                   # "Bins" resource: real_time_bin and per-bin depth.
                   "`real_time_bin`", "Only applicable if sensor orientation is up or down"):
        assert phrase in body, phrase


def test_noaa_crm_page_states_volume_datums_resolution_and_sign():
    """Per-volume resolution, datums, units and sign re-read from the NCEI page and each .das (issue #10)."""
    meta, body = build_pages.split_frontmatter(
        (ROOT / "wiki/noaa/ncei-coastal-relief-model.md").read_text(encoding="utf-8"))
    assert "https://www.ngdc.noaa.gov/thredds/catalog/crm/cudem/catalog.xml" in meta["sources"]
    assert "https://www.ngdc.noaa.gov/thredds/dodsC/crm/crm_vol3.nc.das" in meta["sources"]
    assert "The library does not establish spatial resolution per volume" not in body
    # .das of crm/crm_vol3.nc: xyz2grd -I3c, z in meters, positive up.
    for phrase in ("`-I3c`", '`positive` "up"', "EPSG:3855", "EPSG:5714",
                   # NCEI product page: the crm/ files are the older 3 arc-second versions.
                   "Older Versions", "crm_vol3_2023.nc", "crm_vol7_2025.nc",
                   "13,201 by 10,801", "28,800 by 28,800"):
        assert phrase in body, phrase


def test_usgs_3dep_page_states_publisher_resolution_coverage_and_datum():
    """Resolution, coverage and vertical datum re-read from the 3DEP service and FGDC metadata (issue #10)."""
    meta, body = build_pages.split_frontmatter(
        (ROOT / "wiki/usgs/3dep-elevation.md").read_text(encoding="utf-8"))
    assert ("https://thor-f5.er.usgs.gov/ngtoc/metadata/waf/elevation/1-3_arc-second/"
            "TX_Houston_B24/USGS_13_n30w096_20260623.xml") in meta["sources"]
    assert "They were not re-read from the USGS pages for this page." not in body
    # FGDC metadata of USGS_13_n30w096_20260623: NAVD 88 in metres, NAD83 horizontal.
    for phrase in ("North American Vertical Datum of 1988", "`altunits` meters",
                   "North American Datum of 1983", "10,812 by 10,812",
                   # Image service catalogue and keyProperties, 26 Dec 2026.
                   "`VerticalDatum`", "`ByAttribute`", "`Best`", "December 21, 2026",
                   "-60.304", "3,922.473", "`NoData`",
                   # TNM products API: five dated versions of n30w096, all under historical/.
                   "USGS_13_n30w096_20260623.tif", "487,781,914",
                   # Catalogue and FGDC labels outside CONUS: NAVD 88 everywhere, realised datum open.
                   "`USGS_13_n22w158_20250611`", "`USGS_13_s14w171_20130911`",
                   "realised datum of the island-area source data"):
        assert phrase in body, phrase


def test_usgs_3dep_page_compares_island_labels_with_the_ngs_datums():
    """NGS GEOID18 technical details name PRVD02 and VIVD09, not NAVD 88, for Puerto Rico and the USVI (issue #10)."""
    meta, body = build_pages.split_frontmatter(
        (ROOT / "wiki/usgs/3dep-elevation.md").read_text(encoding="utf-8"))
    assert "https://geodesy.noaa.gov/GEOID/GEOID18/geoid18_tech_details.shtml" in meta["sources"]
    for phrase in ("Puerto Rico Vertical Datum of 2002 (PRVD02)",
                   "Virgin Islands Vertical Datum of 2009 (VIVD09)",
                   "American Samoa Vertical Datum of 2002 (ASVD02)", "deprecated",
                   "GEOID12B", "Alaska, Hawaii, Guam and Northern Mariana Islands",
                   "Jun 10 2020"):
        assert phrase in body, phrase
    assert "the NGS datum pages load their text by script and returned none to this read" not in body


def test_noaa_crm_page_states_the_mixed_datums_of_the_older_volumes():
    """NCEI product page FAQ: pre-2013 CRMs keep each source's vertical datum (issue #10)."""
    meta, body = build_pages.split_frontmatter(
        (ROOT / "wiki/noaa/ncei-coastal-relief-model.md").read_text(encoding="utf-8"))
    assert "https://www.ncei.noaa.gov/products/coastal-relief-model" in meta["sources"]
    for phrase in ("not converted to a common vertical datum", "MLLW", "MLW", "NAVD 88",
                   "NGVD 29"):
        assert phrase in body, phrase
    assert "is not tied to a named tidal datum" not in body


def test_bsee_wells_page_states_borehole_field_definitions_and_codes():
    """Borehole field definitions and code lists re-read from the BSEE Data Center (issue #10)."""
    meta, body = build_pages.split_frontmatter(
        (ROOT / "wiki/bsee/wells.md").read_text(encoding="utf-8"))
    for url in ("https://www.data.bsee.gov/Main/HtmlPage.aspx?page=borehole",
                "https://www.data.bsee.gov/Main/HtmlPage.aspx?page=boreholeFields"):
        assert url in meta["sources"], url
    assert "BSEE's own field definitions, depth units and code lists were not read for this page." not in body
    for phrase in (
            # Field Definitions for Boreholes: units as BSEE states them, and those it leaves out.
            "Field Definitions for Boreholes", "from the rig kelly bushing to the mean sea level",
            "`WELL_BORE_TVD`", "in feet", "states no unit for", "API Bulletin D12A",
            # boreholeFields code lists.
            "`C` Core Test", "`S` Strat Test", "`VCW` Volume Chamber Well", "`TA` Temporarily Abandoned",
            "`BP` Bypass", "`CT` Core Test Well",
            # Delimited file of 26 Dec 2026 against the definitions page.
            "26 columns", "`CASING_CUT_CODE`", "`UNDWTR_COMP_STUB`", "`REGION_CODE`",
            "74a76c3f…18a966be"):
        assert phrase in body, phrase


def test_bsee_wells_page_states_apd_field_definitions():
    """APD/AST/ABP field definitions read from the BSEE Data Center (issue #10)."""
    meta, body = build_pages.split_frontmatter(
        (ROOT / "wiki/bsee/wells.md").read_text(encoding="utf-8"))
    url = "https://www.data.bsee.gov/Well/APD/FieldDefinitions.aspx"
    assert url in meta["sources"], url
    assert "For the eWell and APD files they were not read." not in body
    for phrase in (
            "APD/AST/ABP Online Query Field Definitions", "`APD_RECEIVED_DT`", "`APD_APRV_DATE`",
            "received by the district office", "from the water level to the mud line",
            # Delimited member of 26 Dec 2026 against the definitions page.
            "`mv_apddata_all`", "`WELL_NAME_SFIX`", "67df0ac0…8b939979",
            "`mv_apd_main_all` is not covered"):
        assert phrase in body, phrase


def test_bsee_incidents_page_states_incinv_field_definitions():
    """Incident Investigations field definitions read from the BSEE Data Center (issue #10)."""
    meta, body = build_pages.split_frontmatter(
        (ROOT / "wiki/bsee/incidents.md").read_text(encoding="utf-8"))
    url = "https://www.data.bsee.gov/Other/DataTables/FieldDefinitions.aspx?page=incinv"
    assert url in meta["sources"], url
    assert "BSEE's own field definitions were not read for this page" not in body
    for phrase in (
            "Incident Investigations Field Definitions",
            "An indicator of whether a panel was formed to investigate the incident",
            "completion level of a study",
            # ACCIDENT_TYPE is read by the library but not on the definitions page.
            "`ACCIDENT_TYPE` is not on the page"):
        assert phrase in body, phrase


def test_bsee_deepqual_page_states_field_definitions():
    """Deepwater qualified field definitions read from the BSEE Data Center (issue #10)."""
    meta, body = build_pages.split_frontmatter(
        (ROOT / "wiki/bsee/deepwater-qualified-fields.md").read_text(encoding="utf-8"))
    url = "https://www.data.bsee.gov/Other/DataTables/FieldDefinitions.aspx"
    assert url in meta["sources"], url
    assert "BSEE's own field definitions were not read for this page" not in body
    for phrase in (
            "Deepwater Natural Gas and Oil Qualified Field Definitions",
            "average water depth for all wells drilled in that field",
            "capable of production in paying quantities",
            "no longer associated with a field"):
        assert phrase in body, phrase


def test_bsee_wells_page_states_eor_and_apm_field_definitions():
    """eWell EOR and APM field definitions read from the BSEE Data Center (issue #10)."""
    meta, body = build_pages.split_frontmatter(
        (ROOT / "wiki/bsee/wells.md").read_text(encoding="utf-8"))
    for url in ("https://www.data.bsee.gov/Well/eWellEOR/FieldDefinitions.aspx",
                "https://www.data.bsee.gov/Well/eWellAPM/FieldDefinitions.aspx"):
        assert url in meta["sources"], url
    assert "For the eWell files and the APD member `mv_apd_main_all` they were not read." not in body
    for phrase in (
            "eWell EOR Online Query Field Definitions", "eWell APM Online Query Field Definitions",
            "`SUBSEA_TREE_HEIGHT_AML`", "`OBSTRUCTION_TYPE_CD`", "`WELL_NM_BP_SFIX`",
            # Delimited members of 26 Dec 2026 against the definitions pages.
            "`SN_EOR`, `EOR_OPERATION_CD` and `OPERATIONAL_NARRATIVE`", "386fa81c…f8775d13",
            "3ec2f398…9733b6fd",
            "`RIG_NAME` and `RIG_TYPE_CODE` are not on the APM page"):
        assert phrase in body, phrase


def test_bsee_wells_page_states_war_field_definitions():
    """eWell WAR field definitions read from the BSEE Data Center (issue #10)."""
    meta, body = build_pages.split_frontmatter(
        (ROOT / "wiki/bsee/wells.md").read_text(encoding="utf-8"))
    assert "https://www.data.bsee.gov/Well/eWellWAR/FieldDefinitions.aspx" in meta["sources"]
    for phrase in (
            "eWell WAR Online Query Field Definitions", "`SN_WAR`", "`WAR_START_DT`",
            "`RAM_TST_PRSS`", "in pounds per square inch", "exactly the 23 headers of the `mv_war_main`",
            "e1b8f898…2ae6c19e", "publishes none of their values"):
        assert phrase in body, phrase
