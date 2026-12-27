%define device gt510wifi
%define kernel_arch arm64
%define device_target_cpu aarch64

%define extra_config sfos-gt510wifi_defconfig
%define defconfig %{extra_config}
%define source_directory linux
%define apply_patches 1

%define build_modules 1
%define build_Image 1
%define kernel_image Image.gz

%define ramdisk_directory ramdisk

%define deviceinfo_dtb qcom/msm8916-samsung-gt510.dtb
%define deviceinfo_append_dtb true
%define deviceinfo_kernel_cmdline earlycon console=ttyMSM0,115200
%define deviceinfo_flash_pagesize 2048
%define deviceinfo_flash_offset_base 0x80000000
%define deviceinfo_flash_offset_kernel 0x00080000
%define deviceinfo_flash_offset_ramdisk 0x02000000
%define deviceinfo_flash_offset_second 0x00f00000
%define deviceinfo_flash_offset_tags 0x01e00000
%define deviceinfo_bootimg_header_version 0
%define deviceinfo_bootimg_os_version 0
%define deviceinfo_bootimg_os_patch_level 0

Version:        7.0.0
Release:        1

Provides:       droid-hal-gt510wifi-kernel
Provides:       droid-hal-gt510wifi-kernel-modules

%include kernel-adaptation-simplified/kernel-adaptation-simplified.inc
