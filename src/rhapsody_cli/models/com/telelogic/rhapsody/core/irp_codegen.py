"""Codegen model-element wrappers (auto-generated stubs)."""

from typing import TYPE_CHECKING, Optional

from rhapsody_cli.application import RhapsodyApplication
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query import IRPSearchQuery

if TYPE_CHECKING:
    from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_sequence_diagram import IRPSequenceDiagram


class IRPBaseExternalCodeGeneratorTool(IRPModelElement):
    """Wraps ``IRPBaseExternalCodeGeneratorTool``."""

    # IRPBaseExternalCodeGeneratorTool method parity checklist:
    # [x] advance_code_gen_progress_bar    [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [x] should_abort_code_generation    [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [x] write_code_gen_message          [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # No deprecated IRPBaseExternalCodeGeneratorTool methods.

    def advance_code_gen_progress_bar(self) -> None:
        """Advances the code generation progress bar.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPBaseExternalCodeGeneratorTool::advanceCodeGenProgressBar()
        """
        self.call_com(lambda: self._com.advanceCodeGenProgressBar())

    def should_abort_code_generation(self) -> int:
        """Returns whether code generation should be aborted.

        Returns:
            int: Non-zero if code generation should be aborted, zero otherwise.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPBaseExternalCodeGeneratorTool::shouldAbortCodeGeneration()
        """
        return int(self.call_com(lambda: self._com.shouldAbortCodeGeneration()))

    def write_code_gen_message(self, msg: str) -> None:
        """Writes a code generation message.

        Args:
            msg: The message to write.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPBaseExternalCodeGeneratorTool::writeCodeGenMessage(java.lang.String msg)
        """
        self.call_com(lambda: self._com.writeCodeGenMessage(msg))


class IRPCodeGenerator(IRPModelElement):
    """Wraps ``IRPCodeGenerator``."""

    # IRPCodeGenerator method parity checklist:
    # [x] get_code_annotations           [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] get_generated_file_names        [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] get_interface_name             [x] impl (inherited from rp_model_element)
    # No deprecated IRPCodeGenerator methods.

    def get_code_annotations(self, element: "IRPModelElement", b_spec_file: int) -> "IRPCollection":
        """Returns code annotations for the given model element.

        Args:
            element: The model element to get code annotations for.
            b_spec_file: Whether to include specification file annotations.

        Returns:
            IRPCollection: A collection of code annotations for the element.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPCodeGenerator::getCodeAnnotations(com.telelogic.rhapsody.core.IRPModelElement element, int bSpecFile)
        """
        return IRPCollection(self.call_com(lambda: self._com.getCodeAnnotations(element._com, b_spec_file)))

    def get_generated_file_names(self, element: "IRPModelElement") -> "IRPCollection":
        """Returns the generated file names for the given model element.

        Args:
            element: The model element to get generated file names for.

        Returns:
            IRPCollection: A collection of generated file names for the element.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPCodeGenerator::getGeneratedFileNames(com.telelogic.rhapsody.core.IRPModelElement element)
        """
        return IRPCollection(self.call_com(lambda: self._com.getGeneratedFileNames(element._com)))


class IRPExternalCheckRegistry(IRPModelElement):
    """Wraps ``IRPExternalCheckRegistry``."""

    # IRPExternalCheckRegistry method parity checklist:
    # [x] append_failed_elements_comments [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] get_interface_name             [x] impl (inherited from rp_model_element)
    # [x] set_failed_elements_comments    [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # No deprecated IRPExternalCheckRegistry methods.

    def append_failed_elements_comments(self, str_val: str) -> None:
        """Appends comments for failed elements.

        Args:
            str_val: The comments string to append.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPExternalCheckRegistry::appendFailedElementsComments(java.lang.String strVal)
        """
        self.call_com(lambda: self._com.appendFailedElementsComments(str_val))

    def set_failed_elements_comments(self, str_val: str) -> None:
        """Sets the comments for failed elements.

        Args:
            str_val: The comments string to set.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPExternalCheckRegistry::setFailedElementsComments(java.lang.String strVal)
        """
        self.call_com(lambda: self._com.setFailedElementsComments(str_val))


class IRPExternalRoundtripInvoker(IRPModelElement):
    """Wraps ``IRPExternalRoundtripInvoker``."""

    # IRPExternalRoundtripInvoker method parity checklist:
    # [x] get_interface_name             [x] impl (inherited from rp_model_element)
    # No deprecated IRPExternalRoundtripInvoker methods.


class IRPIntegrator(IRPModelElement):
    """Wraps ``IRPIntegrator``."""

    # IRPIntegrator method parity checklist:
    # [x] get_interface_name             [x] impl (inherited from rp_model_element)
    # No deprecated IRPIntegrator methods.


class IRPRhapsodyServer(IRPModelElement):
    """Wraps ``IRPRhapsodyServer``."""

    # IRPRhapsodyServer method parity checklist:
    # [x] get_application               [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] get_hidden_application         [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] get_interface_name             [x] impl (inherited from rp_model_element)
    # [x] get_uninitialized_application  [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] initialize_application        [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # No deprecated IRPRhapsodyServer methods.

    def get_application(self) -> "RhapsodyApplication":
        """Returns the Rhapsody application.

        Returns:
            RhapsodyApplication: The IRPApplication instance.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPRhapsodyServer::getApplication()
        """
        return RhapsodyApplication(self.call_com(lambda: self._com.getApplication()))

    def get_hidden_application(self) -> "RhapsodyApplication":
        """Returns a hidden Rhapsody application instance.

        Returns:
            RhapsodyApplication: The hidden IRPApplication instance.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPRhapsodyServer::getHiddenApplication()
        """
        return RhapsodyApplication(self.call_com(lambda: self._com.getHiddenApplication()))

    def get_uninitialized_application(self) -> "RhapsodyApplication":
        """Returns an uninitialized Rhapsody application instance.

        Returns:
            RhapsodyApplication: The uninitialized IRPApplication instance.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPRhapsodyServer::getUninitializedApplication()
        """
        return RhapsodyApplication(self.call_com(lambda: self._com.getUninitializedApplication()))

    def initialize_application(self, p_val: "RhapsodyApplication") -> None:
        """Initializes the Rhapsody application.

        Args:
            p_val: The IRPApplication instance to initialize.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPRhapsodyServer::initializeApplication(com.telelogic.rhapsody.core.IRPApplication pVal)
        """
        self.call_com(lambda: self._com.initializeApplication(p_val._com))


class IRPRoundTrip(IRPModelElement):
    """Wraps ``IRPRoundTrip``."""

    # IRPRoundTrip method parity checklist:
    # [x] get_interface_name             [x] impl (inherited from rp_model_element)
    # [x] roundtrip_file                [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # No deprecated IRPRoundTrip methods.

    def roundtrip_file(self, filename: str, re_generate_file: int) -> "IRPCollection":
        """Roundtrips a file, importing external changes back into the model.

        Args:
            filename: The name of the file to roundtrip.
            re_generate_file: Whether to regenerate the file.

        Returns:
            IRPCollection: A collection of elements affected by the roundtrip.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPRoundTrip::roundtripFile(java.lang.String filename, int reGenerateFile)
        """
        return IRPCollection(self.call_com(lambda: self._com.roundtripFile(filename, re_generate_file)))


def _cast_search_manager_dispatch(com_obj: object) -> object:
    """Cast a generic pywin dispatch to the concrete search-manager interface."""
    try:
        from win32com.client import CastTo, DispatchBaseClass
    except ImportError:
        return com_obj
    if isinstance(com_obj, DispatchBaseClass):
        return CastTo(com_obj, "IRPSearchManager")
    return com_obj


class IRPSearchManager(IRPModelElement):
    """Wraps ``IRPSearchManager``: used to carry out a search in a Rhapsody model."""

    def __init__(self, com_obj: object) -> None:
        super().__init__(_cast_search_manager_dispatch(com_obj))

    # IRPSearchManager method parity checklist:
    # [x] create_search_query            [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] search                       [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] search_and_show_results         [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] search_async                  [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] get_interface_name             [x] impl (inherited from rp_model_element)
    # No deprecated IRPSearchManager methods.

    def create_search_query(self) -> "IRPSearchQuery":
        """Creates a search query object.

        Returns:
            IRPSearchQuery: The search query object that was created.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPSearchManager::createSearchQuery()
        """
        return IRPSearchQuery(self.call_com(lambda: self._com.CreateSearchQuery()))

    def search(self, p_search_query: "IRPSearchQuery") -> "IRPCollection":
        """Searches the model using the specified search query.

        Args:
            p_search_query: The search query to use to search the model.

        Returns:
            IRPCollection: Collection of the model elements returned by the search.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPSearchManager::search(com.telelogic.rhapsody.core.IRPSearchQuery pSearchQuery)
        """
        return IRPCollection(self.call_com(lambda: self._com.Search(p_search_query._com)))

    def search_and_show_results(self, p_search_query: "IRPSearchQuery") -> None:
        """Searches the model using the specified search query, and shows the
        results in the Search tab of the Output window.

        Args:
            p_search_query: The search query to use to search the model.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPSearchManager::searchAndShowResults(com.telelogic.rhapsody.core.IRPSearchQuery pSearchQuery)
        """
        self.call_com(lambda: self._com.SearchAndShowResults(p_search_query._com))

    def search_async(self, p_search_query: "IRPSearchQuery") -> None:
        """Searches the model asynchronously, allowing you to continue working
        in Rhapsody.

        Args:
            p_search_query: The search query to use to search the model.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPSearchManager::searchAsync(com.telelogic.rhapsody.core.IRPSearchQuery pSearchQuery)
        """
        self.call_com(lambda: self._com.SearchAsync(p_search_query._com))


class IRPSearchResult(IRPModelElement):
    """Wraps ``IRPSearchResult``."""

    # IRPSearchResult method parity checklist:
    # [x] get_interface_name             [x] impl (inherited from rp_model_element)
    # [x] get_matched_field              [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] get_matched_fields             [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] get_matched_object             [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] get_name                      [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # No deprecated IRPSearchResult methods.

    def get_matched_field(self) -> str:
        """Returns the property matchedField.

        Returns:
            str: The matched field.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPSearchResult::getMatchedField()
        """
        return str(self._get_method_or_property(self._com, "getMatchedField", "matchedField"))

    def get_matched_fields(self) -> "IRPCollection":
        """Returns the property matchedFields.

        Returns:
            IRPCollection: The matched fields.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPSearchResult::getMatchedFields()
        """
        return IRPCollection(self._get_method_or_property(self._com, "getMatchedFields", "matchedFields"))

    def get_matched_object(self) -> Optional["IRPModelElement"]:
        """Returns the property matchedObject.

        Returns:
            Optional[IRPModelElement]: The matched model element.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPSearchResult::getMatchedObject()
        """
        return self.wrap(self._get_method_or_property(self._com, "getMatchedObject", "matchedObject"))

    def get_name(self) -> str:
        """Returns the property name.

        Returns:
            str: The name.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPSearchResult::getName()
        """
        return str(self.get_com_property(self._com, "name"))


class IRPCodeGenSimplifiersRegistry(IRPBaseExternalCodeGeneratorTool):
    """Wraps ``IRPCodeGenSimplifiersRegistry``."""

    # IRPCodeGenSimplifiersRegistry method parity checklist:
    # [x] get_interface_name             [x] impl (inherited from rp_model_element)
    # [x] notify_simplification_done     [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [inherited] irp_base_external_code_generator_tool methods (covered by rp_base_external_code_generator_tool checklist)
    # No deprecated IRPCodeGenSimplifiersRegistry methods.

    def notify_simplification_done(self) -> None:
        """Notifies that simplification is done.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPCodeGenSimplifiersRegistry::notifySimplificationDone()
        """
        self.call_com(lambda: self._com.notifySimplificationDone())


class IRPExternalCodeGeneratorInvoker(IRPBaseExternalCodeGeneratorTool):
    """Wraps ``IRPExternalCodeGeneratorInvoker``."""

    # IRPExternalCodeGeneratorInvoker method parity checklist:
    # [x] get_interface_name             [x] impl (inherited from rp_model_element)
    # [x] notify_generation_done         [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [inherited] irp_base_external_code_generator_tool methods (covered by rp_base_external_code_generator_tool checklist)
    # No deprecated IRPExternalCodeGeneratorInvoker methods.

    def notify_generation_done(self) -> None:
        """Notifies that code generation is done.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPExternalCodeGeneratorInvoker::notifyGenerationDone()
        """
        self.call_com(lambda: self._com.notifyGenerationDone())
