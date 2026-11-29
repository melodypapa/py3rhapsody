"""`model search <text>` — search the model via IRPSearchManager (Task 6).

Wrapper anchors (verified): ``get_search_manager()`` (irp_application.py:235),
``create_search_query()`` (irp_codegen.py:420), ``search(p_search_query)`` →
IRPCollection (:434), ``set_search_text`` (:1593), ``set_search_scope_object``
(:1578), ``add_filter_element_type`` (:579), ``set_match_case`` (:1513).
No COM in unit tests; no ``search_and_show_results`` (it opens a GUI dialog).
"""

from typing import List
from unittest.mock import MagicMock, patch

import pytest

from rhapsody_cli.actions.model.search import ModelSearchAction
from rhapsody_cli.exceptions import CliExecutionError


def _action() -> ModelSearchAction:
    return ModelSearchAction()


def _app_with_results(results: List[object]) -> MagicMock:
    app = MagicMock()
    manager = app.get_search_manager.return_value
    collection = MagicMock()
    collection.__iter__.return_value = iter(results)
    manager.search.return_value = collection
    return app


def test_search_configures_query_and_renders_rows(capsys: pytest.CaptureFixture) -> None:
    action = _action()
    element = MagicMock()
    element.name = "TempSensor"
    element.metaClass = "Class"
    element.GUID = "abc-123"
    app = _app_with_results([element])

    with patch.object(action, "_connect_app", return_value=app):
        action.execute(MagicMock(text="Temp", scope=None, element_type=None, format="table"))

    manager = app.get_search_manager.return_value
    query = manager.create_search_query.return_value
    query.set_search_text.assert_called_once_with("Temp")
    manager.search.assert_called_once_with(query)
    out = capsys.readouterr().out
    assert "TempSensor" in out and "Class" in out


def test_search_json_payload(capsys: pytest.CaptureFixture) -> None:
    import json

    action = _action()
    element = MagicMock()
    element.name = "TempSensor"
    element.metaClass = "Class"
    element.GUID = "abc-123"
    app = _app_with_results([element])

    with patch.object(action, "_connect_app", return_value=app):
        action.execute(MagicMock(text="Temp", scope=None, element_type=None, format="json"))

    payload = json.loads(capsys.readouterr().out)
    assert payload == [{"name": "TempSensor", "meta_class": "Class", "guid": "abc-123"}]


def test_search_empty_collection_yields_empty_json(capsys: pytest.CaptureFixture) -> None:
    import json

    action = _action()
    app = _app_with_results([])

    with patch.object(action, "_connect_app", return_value=app):
        action.execute(MagicMock(text="Nothing", scope=None, element_type=None, format="json"))

    assert json.loads(capsys.readouterr().out) == []


def test_search_applies_optional_scope_and_type_filter() -> None:
    action = _action()
    app = _app_with_results([])
    scope_element = MagicMock()

    with patch.object(action, "_connect_app", return_value=app):
        with patch.object(action, "_resolve_container_or_element", return_value=scope_element):
            action.execute(MagicMock(text="Temp", scope="Sensors", element_type="Class", format="json"))

    query = app.get_search_manager.return_value.create_search_query.return_value
    query.set_search_scope_object.assert_called_once_with(scope_element)
    query.add_filter_element_type.assert_called_once_with("Class")


def test_search_requires_text() -> None:
    action = _action()
    with patch.object(action, "_connect_app", return_value=MagicMock()):
        with pytest.raises(CliExecutionError) as exc_info:
            action.execute(MagicMock(text="", scope=None, element_type=None, format="json"))
    assert exc_info.value.exit_code == 2
    assert exc_info.value.category == "validation"


def test_search_accepts_already_wrapped_elements(capsys: pytest.CaptureFixture) -> None:
    import json

    from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_class import IRPClass
    from tests.unit.models.fakes import make_fake_element

    action = _action()
    fake = make_fake_element("Class", properties={"name": "Wrapped", "metaClass": "Class", "GUID": "g-1"})
    app = _app_with_results([IRPClass(fake)])

    with patch.object(action, "_connect_app", return_value=app):
        action.execute(MagicMock(text="Wrapped", scope=None, element_type=None, format="json"))

    assert json.loads(capsys.readouterr().out) == [{"name": "Wrapped", "meta_class": "Class", "guid": "g-1"}]
