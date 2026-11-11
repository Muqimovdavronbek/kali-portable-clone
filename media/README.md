# Demonstration video and frames

[Existing video](Kali_real_monitor_video.mp4): 1920×1080, approximately 7:43. It was recorded in virtual machines using real Kali/Clonezilla interfaces and demo disks. The video file remains unchanged.

| Time | Chapter |
| --- | --- |
| 00:00 | Demo disk names |
| 00:20 | Source, target and boot USB |
| 00:44 | Root partition and test file |
| 01:06 | ISO and demo USB writing |
| 01:39 | Start Clonezilla |
| 02:05 | Language, keyboard and mode |
| 02:56 | Source disk |
| 03:19 | Target disk |
| 03:43 | Partition table and confirmations |
| 04:43 | Copying |
| 05:12 | EFI explanation for the Legacy demo |
| 06:02 | Removable GRUB loader |
| 06:30 | VM with only the external disk |
| 06:56 | Booted clone and test file |
| 07:20 | UUID and real disk layout |

Frames were extracted from this recording. The disk-map SVG explains device roles; it is not a terminal screenshot.

If GitHub cannot play the MP4, download the raw file and open it in a media player. Existing subtitle files are retained.

Demo device names can differ between environments. Its EFI partition boundaries must not be copied onto another disk. Follow the [UEFI guide](../docs/05_UEFI.md) and [verified ISO write procedure](../docs/03_FLASH.md) for actual operations.

Metadata is recorded in `manifest.json`.
