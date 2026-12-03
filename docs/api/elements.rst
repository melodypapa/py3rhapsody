Elements

.. automodule:: rhapsody_cli.models.elements
   :members:
   :undoc-members:
   :show-inheritance:

Supported Element Types
-----------------------

rhapsody-cli provides wrapper classes for all major Rhapsody element types:

**Structural Elements**

* IRPProject - Project container
* IRPPackage - Package container
* IRPActor - Actor in a Rhapsody model
* IRPUseCase - Use case
* RPInstance - Object instance
* RPDiagram - Diagram
* IRPStatechart - Statechart behavior

**Behavioral Elements**

* IRPAttribute - Class attribute
* IRPOperation - Class operation
* RPParameter - Operation parameter
* IRPClassifier - Base classifier

**Other Elements**

* IRPRequirement - Requirement element
* RPConnector - Connection between elements

All element types inherit from ``IRPModelElement`` and follow the same interface patterns.

See :doc:`../user_guide/working_with_elements` for usage examples.

Java Package API Reference
--------------------------

`com.telelogic.rhapsody.core`
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~


.. toctree::
   :maxdepth: 1

   com/telelogic/rhapsody/core/irp_accept_event_action
   com/telelogic/rhapsody/core/irp_accept_time_event
   com/telelogic/rhapsody/core/irp_action
   com/telelogic/rhapsody/core/irp_action_block
   com/telelogic/rhapsody/core/irp_activity_diagram
   com/telelogic/rhapsody/core/irp_ascii_file
   com/telelogic/rhapsody/core/irp_actor
   com/telelogic/rhapsody/core/irp_annotation
   com/telelogic/rhapsody/core/irp_application
   com/telelogic/rhapsody/core/irp_argument
   com/telelogic/rhapsody/core/irp_base_external_code_generator_tool
   com/telelogic/rhapsody/core/irp_association_class
   com/telelogic/rhapsody/core/irp_association_role
   com/telelogic/rhapsody/core/irp_ax_view_ctrl
   com/telelogic/rhapsody/core/irp_attribute
   com/telelogic/rhapsody/core/irp_call_operation
   com/telelogic/rhapsody/core/irp_class
   com/telelogic/rhapsody/core/irp_classifier
   com/telelogic/rhapsody/core/irp_classifier_role
   com/telelogic/rhapsody/core/irp_collaboration
   com/telelogic/rhapsody/core/irp_collaboration_diagram
   com/telelogic/rhapsody/core/irp_collection
   com/telelogic/rhapsody/core/irp_comment
   com/telelogic/rhapsody/core/irp_condition_mark
   com/telelogic/rhapsody/core/irp_connector
   com/telelogic/rhapsody/core/irp_component
   com/telelogic/rhapsody/core/irp_component_diagram
   com/telelogic/rhapsody/core/irp_component_instance
   com/telelogic/rhapsody/core/irp_code_gen_simplifiers_registry
   com/telelogic/rhapsody/core/irp_code_generator
   com/telelogic/rhapsody/core/irp_configuration
   com/telelogic/rhapsody/core/irp_controlled_file
   com/telelogic/rhapsody/core/irp_constraint
   com/telelogic/rhapsody/core/irp_dependency
   com/telelogic/rhapsody/core/irp_diag_synth_api
   com/telelogic/rhapsody/core/irp_deployment_diagram
   com/telelogic/rhapsody/core/irp_destruction_event
   com/telelogic/rhapsody/core/irp_diagram
   com/telelogic/rhapsody/core/irp_event
   com/telelogic/rhapsody/core/irp_event_reception
   com/telelogic/rhapsody/core/irp_execution_occurrence
   com/telelogic/rhapsody/core/irp_external_check_registry
   com/telelogic/rhapsody/core/irp_external_code_generator_invoker
   com/telelogic/rhapsody/core/irp_external_ide_registry
   com/telelogic/rhapsody/core/irp_external_roundtrip_invoker
   com/telelogic/rhapsody/core/irp_file
   com/telelogic/rhapsody/core/irp_file_fragment
   com/telelogic/rhapsody/core/irp_generalization
   com/telelogic/rhapsody/core/irp_graph_edge
   com/telelogic/rhapsody/core/irp_graph_element
   com/telelogic/rhapsody/core/irp_graph_node
   com/telelogic/rhapsody/core/irp_graphical_property
   com/telelogic/rhapsody/core/irp_java_plugins
   com/telelogic/rhapsody/core/irp_guard
   com/telelogic/rhapsody/core/irp_hyperlink
   com/telelogic/rhapsody/core/irp_image_map
   com/telelogic/rhapsody/core/irp_integrator
   com/telelogic/rhapsody/core/irp_instance
   com/telelogic/rhapsody/core/irp_instance_specification
   com/telelogic/rhapsody/core/irp_instance_slot
   com/telelogic/rhapsody/core/irp_instance_value
   com/telelogic/rhapsody/core/irp_internal_oem_plugin
   com/telelogic/rhapsody/core/irp_interaction_occurrence
   com/telelogic/rhapsody/core/irp_interaction_operand
   com/telelogic/rhapsody/core/irp_interaction_operator
   com/telelogic/rhapsody/core/irp_interface_item
   com/telelogic/rhapsody/core/irp_link
   com/telelogic/rhapsody/core/irp_literal_specification
   com/telelogic/rhapsody/core/irp_matrix_layout
   com/telelogic/rhapsody/core/irp_matrix_view
   com/telelogic/rhapsody/core/irp_message
   com/telelogic/rhapsody/core/irp_message_point
   com/telelogic/rhapsody/core/irp_model_element
   com/telelogic/rhapsody/core/irp_module
   com/telelogic/rhapsody/core/irp_node
   com/telelogic/rhapsody/core/irp_object_model_diagram
   com/telelogic/rhapsody/core/irp_operation
   com/telelogic/rhapsody/core/ir_pow_list_listener
   com/telelogic/rhapsody/core/ir_pow_pane_mgr
   com/telelogic/rhapsody/core/ir_pow_text_listener
   com/telelogic/rhapsody/core/irp_package
   com/telelogic/rhapsody/core/irp_progress_bar
   com/telelogic/rhapsody/core/irp_panel_diagram
   com/telelogic/rhapsody/core/irp_pin
   com/telelogic/rhapsody/core/irp_plug_in_window
   com/telelogic/rhapsody/core/irp_port
   com/telelogic/rhapsody/core/irp_profile
   com/telelogic/rhapsody/core/irp_project
   com/telelogic/rhapsody/core/irp_relation
   com/telelogic/rhapsody/core/irp_requirement
   com/telelogic/rhapsody/core/irp_round_trip
   com/telelogic/rhapsody/core/irp_rhapsody_server
   com/telelogic/rhapsody/core/irp_search_manager
   com/telelogic/rhapsody/core/irp_search_query
   com/telelogic/rhapsody/core/irp_search_result
   com/telelogic/rhapsody/core/irp_selection
   com/telelogic/rhapsody/core/irp_sequence_diagram
   com/telelogic/rhapsody/core/irp_state
   com/telelogic/rhapsody/core/irp_state_vertex
   com/telelogic/rhapsody/core/irp_statechart
   com/telelogic/rhapsody/core/irp_statechart_diagram
   com/telelogic/rhapsody/core/irp_stereotype
   com/telelogic/rhapsody/core/irp_structure_diagram
   com/telelogic/rhapsody/core/irp_swimlane
   com/telelogic/rhapsody/core/irp_table_layout
   com/telelogic/rhapsody/core/irp_table_view
   com/telelogic/rhapsody/core/irp_tag
   com/telelogic/rhapsody/core/irp_template_instantiation
   com/telelogic/rhapsody/core/irp_template_instantiation_parameter
   com/telelogic/rhapsody/core/irp_template_parameter
   com/telelogic/rhapsody/core/irp_timing_diagram
   com/telelogic/rhapsody/core/irp_transition
   com/telelogic/rhapsody/core/irp_trigger
   com/telelogic/rhapsody/core/irp_sysml_port
   com/telelogic/rhapsody/core/irp_type
   com/telelogic/rhapsody/core/irp_unit
   com/telelogic/rhapsody/core/irp_use_case
   com/telelogic/rhapsody/core/irp_use_case_diagram
   com/telelogic/rhapsody/core/irp_value_specification
   com/telelogic/rhapsody/core/irp_variable
