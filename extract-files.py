#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

from extract_utils.fixups_blob import (
    blob_fixup,
    blob_fixups_user_type,
)
from extract_utils.fixups_lib import (
    lib_fixup_remove_proto_version_suffix,
    lib_fixups as default_lib_fixups,
    lib_fixups_user_type,
)
from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)

namespace_imports = [
    'device/lava/LXX521',
]

blob_fixups: blob_fixups_user_type = {
    # Isolate the vendor Bluetooth Audio V3 session stack.
    (
        'vendor/lib/hw/audio.bluetooth.default.so',
        'vendor/lib64/hw/audio.bluetooth.default.so',
    ): blob_fixup()
        .replace_needed(
            'libbluetooth_audio_session.so',
            'libbluetooth_audio_session_vendor_legacy.so',
        ),

    (
        'vendor/lib/libbluetooth_audio_session_vendor_legacy.so',
        'vendor/lib64/libbluetooth_audio_session_vendor_legacy.so',
    ): blob_fixup()
        .replace_needed(
            'libbluetooth_audio_session_aidl.so',
            'libbluetooth_audio_session_aidl_vendor_legacy.so',
        ),

    # MediaTek Bluetooth: Common V1 -> V2.
    (
        'vendor/lib/vendor.mediatek.hardware.bluetooth.audio-V1-ndk.so',
        'vendor/lib64/vendor.mediatek.hardware.bluetooth.audio-V1-ndk.so',
    ): blob_fixup()
        .replace_needed(
            'android.hardware.audio.common-V1-ndk.so',
            'android.hardware.audio.common-V2-ndk.so',
        ),

    'vendor/lib64/libmtkcam_hal_aidl_common.so': blob_fixup()
        .replace_needed(
            'android.hardware.camera.common-V2-ndk.so',
            'android.hardware.camera.common-V1-ndk.so',
        ),
    'vendor/lib64/mt6878/libmtkcam_hal_aidl_common.so': blob_fixup()
        .replace_needed(
            'android.hardware.camera.common-V2-ndk.so',
            'android.hardware.camera.common-V1-ndk.so',
        ),

    # Android 15 graphics compatibility: Common V4 -> V6.
    (
        'vendor/bin/hw/android.hardware.graphics.allocator-V2-service-mediatek.mt6878',
        'vendor/bin/hw/mt6878/android.hardware.graphics.allocator-V2-service-mediatek.mt6878',
        'vendor/lib/egl/libGLES_mali.so',
        'vendor/lib/egl/mt6878/libGLES_mali.so',
        'vendor/lib/hw/mapper.mediatek.so',
        'vendor/lib/hw/mt6878/android.hardware.graphics.allocator-V2-mediatek.so',
        'vendor/lib/hw/mt6878/android.hardware.graphics.mapper@4.0-impl-mediatek.so',
        'vendor/lib/hw/mt6878/mapper.mediatek.so',
        'vendor/lib/libcodec2_fsr.so',
        'vendor/lib/vendor.mediatek.hardware.pq_aidl-V2-ndk.so',
        'vendor/lib/vendor.mediatek.hardware.pq_aidl-V7-ndk.so',
        'vendor/lib64/egl/libGLES_mali.so',
        'vendor/lib64/egl/mt6878/libGLES_mali.so',
        'vendor/lib64/hw/mapper.mediatek.so',
        'vendor/lib64/hw/mt6878/android.hardware.graphics.allocator-V2-mediatek.so',
        'vendor/lib64/hw/mt6878/android.hardware.graphics.mapper@4.0-impl-mediatek.so',
        'vendor/lib64/hw/mt6878/mapper.mediatek.so',
        'vendor/lib64/libaimemc.so',
        'vendor/lib64/libcodec2_fsr.so',
        'vendor/lib64/libcodec2_vpp_AIMEMC_plugin.so',
        'vendor/lib64/libcodec2_vpp_AISR_plugin.so',
        'vendor/lib64/vendor.mediatek.hardware.camera.isphal-V1-ndk.so',
        'vendor/lib64/vendor.mediatek.hardware.pq_aidl-V2-ndk.so',
        'vendor/lib64/vendor.mediatek.hardware.pq_aidl-V4-ndk.so',
        'vendor/lib64/vendor.mediatek.hardware.pq_aidl-V7-ndk.so',
    ): blob_fixup()
        .replace_needed(
            'android.hardware.graphics.common-V4-ndk.so',
            'android.hardware.graphics.common-V6-ndk.so',
        ),

    # Camera gralloc: Common V4 -> V6 and Allocator V1 -> V2.
    (
        'vendor/lib64/libmtkcam_grallocutils.so',
        'vendor/lib64/libmtkcam_grallocutils_aidlv1helper.so',
        'vendor/lib64/mt6878/libmtkcam_grallocutils.so',
    ): blob_fixup()
        .replace_needed(
            'android.hardware.graphics.common-V4-ndk.so',
            'android.hardware.graphics.common-V6-ndk.so',
        )
        .replace_needed(
            'android.hardware.graphics.allocator-V1-ndk.so',
            'android.hardware.graphics.allocator-V2-ndk.so',
        ),

    # MediaTek PQ consumers: V2 -> V7.
    (
        'vendor/lib/libdpframework.so',
        'vendor/lib/libpqsharememory.so',
        'vendor/lib/mt6878/libdpframework.so',
        'vendor/lib64/libdpframework.so',
        'vendor/lib64/libpqsharememory.so',
        'vendor/lib64/mt6878/libdpframework.so',
    ): blob_fixup()
        .replace_needed(
            'vendor.mediatek.hardware.pq_aidl-V2-ndk.so',
            'vendor.mediatek.hardware.pq_aidl-V7-ndk.so',
        ),

    # HWC: PQ V4 -> V7.
    'vendor/lib64/hw/hwcomposer.mtk_common.so': blob_fixup()
        .replace_needed(
            'vendor.mediatek.hardware.pq_aidl-V4-ndk.so',
            'vendor.mediatek.hardware.pq_aidl-V7-ndk.so',
        ),

}

def lib_fixup_legacy_vendor_library(lib: str, partition: str):
    if partition in ("vendor", "odm"):
        return lib + "_legacy"
    return None

lib_fixups: lib_fixups_user_type = {
    **default_lib_fixups,

    # Keep legacy vendor audio clients linked to the stock V2 implementation.
    "av-types-aidl-cpp": lib_fixup_legacy_vendor_library,
    "audioclient-types-aidl-cpp": lib_fixup_legacy_vendor_library,
    "lib_android_keymaster_keymint_utils": lib_fixup_legacy_vendor_library,
    "libkeymint": lib_fixup_legacy_vendor_library,
    "libaudioclient_aidl_conversion": lib_fixup_legacy_vendor_library,
    "libaudio_aidl_conversion_common_ndk": lib_fixup_legacy_vendor_library,

    # Android 15 Protobuf compatibility.
    'libprotobuf-cpp-lite-21.7':
        lib_fixup_remove_proto_version_suffix,
    'libprotobuf-cpp-full-21.7':
        lib_fixup_remove_proto_version_suffix,

}

module = ExtractUtilsModule(
    'LXX521',
    'lava',
    blob_fixups=blob_fixups,
    lib_fixups=lib_fixups,
    namespace_imports=namespace_imports,
)

if __name__ == '__main__':
    utils = ExtractUtils.device(module)
    utils.run()
