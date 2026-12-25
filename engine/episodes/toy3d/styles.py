"""One look per series: fonts, caption colours, transition. wipe = torch | flash | slide | none."""
W=(255,255,255,255)
STYLES={
 'raat':dict(font='YatraOne-Regular',hook_a=(214,230,255,255),hook_b=(255,72,60,255),stroke=(4,8,20,255),cap_bg=(6,12,28,215),cap_fg=(222,234,255,255),chip=(176,28,34,255),btn=(214,230,255,255),btn_fg=(10,18,40,255),wipe='torch'),
 'gaanv':dict(font='YatraOne-Regular',hook_a=W,hook_b=(255,214,60,255),stroke=(60,30,8,255),cap_bg=(74,38,12,225),cap_fg=(255,250,232,255),chip=(214,60,40,255),btn=(255,206,54,255),btn_fg=(60,30,8,255),wipe='slide',flash=(255,206,84),vig=0),
 'sharir':dict(font='Hind-Bold',hook=150,hook_a=W,hook_b=(255,92,70,255),stroke=(16,34,48,255),cap_bg=(14,40,56,225),cap_fg=(236,250,255,255),chip=(226,64,56,255),btn=(64,214,190,255),btn_fg=(8,40,44,255),wipe='flash',flash=(150,240,255),vig=0),
 'naksha':dict(font='YatraOne-Regular',hook=140,hook_a=(255,250,235,255),hook_b=(255,196,72,255),stroke=(14,30,40,255),cap_bg=(12,34,46,220),cap_fg=(255,248,228,255),chip=(220,84,38,255),btn=(255,196,72,255),btn_fg=(30,24,10,255),wipe='none'),
 'asmr':dict(font='YatraOne-Regular',hook=170,hook_a=(255,244,220,255),hook_b=(255,190,70,255),stroke=(60,22,4,255),cap_bg=(60,22,4,210),cap_fg=(255,244,220,255),chip=(200,70,20,255),btn=(255,180,50,255),btn_fg=(60,22,4,255),wipe='flash',flash=(255,190,90)),
}
