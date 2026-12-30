bl_info = {
    "name": "Blender AI Bridge",
    "author": "Blender AI Bridge",
    "version": (0, 1, 0),
    "blender": (5, 2, 0),
    "location": "View3D > Sidebar > AI Bridge",
    "description": "Safely stages AI-generated Python scripts for manual review in Blender",
    "category": "3D View",
}

import bpy

class AIBRIDGE_PG_settings(bpy.types.PropertyGroup):
    script_text: bpy.props.StringProperty(
        name="Script",
        description="Paste a generated Blender Python script here for review",
        default="",
    )

class AIBRIDGE_OT_stage_script(bpy.types.Operator):
    bl_idname = "aibridge.stage_script"
    bl_label = "Create Review Text"
    bl_description = "Create a Blender text datablock for inspection; does not run the script"

    def execute(self, context):
        settings = context.scene.aibridge_settings
        if not settings.script_text.strip():
            self.report({'WARNING'}, "Paste a script first")
            return {'CANCELLED'}

        name = "AI_Bridge_Review.py"
        text_block = bpy.data.texts.get(name)
        if text_block is None:
            text_block = bpy.data.texts.new(name)
        else:
            text_block.clear()
        text_block.write(settings.script_text)
        context.workspace.status_text_set(
            text="AI Bridge: script staged for review; it has NOT been executed."
        )
        self.report({'INFO'}, "Script staged in Blender Text Editor. Review it before running.")
        return {'FINISHED'}

class AIBRIDGE_PT_panel(bpy.types.Panel):
    bl_label = "Blender AI Bridge"
    bl_idname = "AIBRIDGE_PT_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "AI Bridge"

    def draw(self, context):
        layout = self.layout
        settings = context.scene.aibridge_settings
        layout.label(text="Stage a script for review")
        layout.prop(settings, "script_text", text="")
        layout.operator("aibridge.stage_script", icon='TEXT')
        layout.separator()
        layout.label(text="Nothing runs automatically.", icon='INFO')
        layout.label(text="Inspect AI_Bridge_Review.py before running.")

classes = (
    AIBRIDGE_PG_settings,
    AIBRIDGE_OT_stage_script,
    AIBRIDGE_PT_panel,
)

def register():
    for cls in classes:
        bpy.utils.register_class(cls)
    bpy.types.Scene.aibridge_settings = bpy.props.PointerProperty(type=AIBRIDGE_PG_settings)

def unregister():
    if hasattr(bpy.types.Scene, "aibridge_settings"):
        del bpy.types.Scene.aibridge_settings
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)

if __name__ == "__main__":
    register()
