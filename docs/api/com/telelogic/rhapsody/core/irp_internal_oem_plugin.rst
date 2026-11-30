.. _rhapsody-java-interface-IRPInternalOEMPlugin:

IRPInternalOEMPlugin
====================

The ``IRPInternalOEMPlugin`` interface exposes the lifecycle callbacks that Rhapsody invokes on an internal OEM plugin. The registered pywin32 interface exposes these methods under capital spellings.

- **Java interface:** IRPInternalOEMPlugin
- **Java package:** ``com.telelogic.rhapsody.core``
- **JavaDoc description:** The ``IRPInternalOEMPlugin`` interface exposes the callbacks used by internal OEM plugins.
- **Python wrapper:** ``IRPInternalOEMPlugin``
- **Python import:** ``from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPInternalOEMPlugin``
- **Canonical module:** ``rhapsody_cli.models.com.telelogic.rhapsody.core.irp_internal_oem_plugin``

API reference
-------------

``IRPInternalOEMPlugin`` wraps plugin lifecycle callbacks. Python methods use snake_case and call the catalogued capital COM members.

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_internal_oem_plugin.IRPInternalOEMPlugin.active_project_about_to_change

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_internal_oem_plugin.IRPInternalOEMPlugin.active_project_has_changed

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_internal_oem_plugin.IRPInternalOEMPlugin.on_menu_item_select

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_internal_oem_plugin.IRPInternalOEMPlugin.on_menu_item_select_with_parameters

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_internal_oem_plugin.IRPInternalOEMPlugin.rhap_plugin_animation_stopped

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_internal_oem_plugin.IRPInternalOEMPlugin.rhp_plugin_animation_started

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_internal_oem_plugin.IRPInternalOEMPlugin.rhp_plugin_cleanup

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_internal_oem_plugin.IRPInternalOEMPlugin.rhp_plugin_do_command

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_internal_oem_plugin.IRPInternalOEMPlugin.rhp_plugin_final_cleanup

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_internal_oem_plugin.IRPInternalOEMPlugin.rhp_plugin_init

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_internal_oem_plugin.IRPInternalOEMPlugin.rhp_plugin_invoke_item

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_internal_oem_plugin.IRPInternalOEMPlugin.rhp_plugin_on_ide_build_done

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_internal_oem_plugin.IRPInternalOEMPlugin.rhp_plugin_set_application

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_internal_oem_plugin.IRPInternalOEMPlugin.rhp_saving_project
