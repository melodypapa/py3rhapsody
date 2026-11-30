"""Live integration tests for the JavaDoc-owned IRPAnnotation API."""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_annotation import IRPAnnotation
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_class import IRPClass
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject


@pytest.mark.integration
class TestIRPAnnotationIntegration:
    """Exercise annotation-owned behavior with objects from a live project."""

    @staticmethod
    def _unique(prefix: str) -> str:
        return f"{prefix}_{uuid.uuid4().hex}"

    def _create_annotation(self, project: IRPProject, prefix: str) -> tuple[IRPPackage, IRPClass, IRPAnnotation]:
        package = project.add_package(self._unique(f"{prefix}Pkg"))
        owner = package.add_class(self._unique(f"{prefix}Class"))
        # Java API probe: addNewAggr("Annotation") returns a generic RPUnit that
        # is not an IRPAnnotation; "Comment" is a documented annotation type.
        annotation = IRPAnnotation(owner.add_new_aggr("Comment", self._unique(f"{prefix}Note"))._com)
        assert isinstance(annotation, IRPAnnotation)
        return package, owner, annotation

    def test_add_anchor_and_anchored_by_me(self, test_project: IRPProject) -> None:
        package, _, annotation = self._create_annotation(test_project, "Anchor")
        target = package.add_class(self._unique("AnchorTarget"))
        try:
            annotation.add_anchor(target)

            anchored = annotation.anchored_by_me

            assert isinstance(anchored, IRPCollection)
            assert target in list(anchored)
        finally:
            package.delete_from_project()

    def test_remove_anchor(self, test_project: IRPProject) -> None:
        package, _, annotation = self._create_annotation(test_project, "RemoveAnchor")
        target = package.add_class(self._unique("RemoveTarget"))
        try:
            annotation.add_anchor(target)
            assert target in list(annotation.anchored_by_me)

            annotation.remove_anchor(target)

            assert target not in list(annotation.anchored_by_me)
        finally:
            package.delete_from_project()

    def test_anchored_by_me(self, test_project: IRPProject) -> None:
        package, _, annotation = self._create_annotation(test_project, "AnchoredByMe")
        target = package.add_class(self._unique("AnchoredTarget"))
        try:
            annotation.add_anchor(target)

            assert target in list(annotation.anchored_by_me)
        finally:
            package.delete_from_project()

    def test_body(self, test_project: IRPProject) -> None:
        package, _, annotation = self._create_annotation(test_project, "Body")
        try:
            annotation.body = "Annotation body text."

            assert annotation.body == "Annotation body text."
        finally:
            package.delete_from_project()

    def test_specification(self, test_project: IRPProject) -> None:
        package, _, annotation = self._create_annotation(test_project, "Spec")
        try:
            annotation.specification = "Annotation specification text."

            assert annotation.specification == "Annotation specification text."
        finally:
            package.delete_from_project()

    def test_specification_rtf(self, test_project: IRPProject) -> None:
        package, _, annotation = self._create_annotation(test_project, "SpecRtf")
        try:
            rtf = r"{\rtf1\ansi Annotation specification.}"
            annotation.specification = "Annotation specification."
            annotation.specification_rtf = rtf

            assert annotation.specification_rtf == rtf
        finally:
            package.delete_from_project()

    def test_is_specification_rtf(self, test_project: IRPProject) -> None:
        package, _, annotation = self._create_annotation(test_project, "IsSpecRtf")
        try:
            annotation.specification_rtf = r"{\rtf1\ansi Annotation specification.}"

            assert annotation.is_specification_rtf() is True
        finally:
            package.delete_from_project()
