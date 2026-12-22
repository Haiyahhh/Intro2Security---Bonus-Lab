# The crops for the four limits slides (s34a-c), run from deliverables/slides/hoang. Coordinates were measured on the raw screenshots.
set -e
E=evidence; I=images; R="-stroke #FF3030 -strokewidth 2 -fill none"
g(){ echo "( -size $1x8 xc:white )"; }
magick $E/raw_recv_v3_sublime.png $R -draw "rectangle 126,317 366,336" -draw "rectangle 156,470 442,557" -draw "rectangle 126,589 520,625" -draw "rectangle 126,657 556,676" -write mpr:a +delete \( mpr:a -crop 560x21+0+317 +repage \) $(g 560) \( mpr:a -crop 560x90+0+469 +repage \) $(g 560) \( mpr:a -crop 560x39+0+588 +repage \) $(g 560) \( mpr:a -crop 560x21+0+657 +repage \) -append $I/s34a_state_first.png
magick $E/raw_test17_sublime.png $R -draw "rectangle 128,358 437,376" -draw "rectangle 126,562 584,666" -write mpr:a +delete \( mpr:a -crop 600x18+0+292 +repage \) $(g 600) \( mpr:a -crop 600x21+0+357 +repage \) $(g 600) \( mpr:a -crop 600x191+0+477 +repage \) -append $I/s34b_test17.png
magick $E/raw_govdecrypt_sublime.png $R -draw "rectangle 96,479 462,496" -write mpr:a +delete \( mpr:a -crop 480x20+0+391 +repage \) $(g 480) \( mpr:a -crop 480x19+0+478 +repage \) -append $I/s34c_gov_decrypt.png
magick $E/raw_gov_check.png $R -draw "rectangle 3,73 368,105" -crop 690x72+0+38 +repage $I/s34c_gov_check.png
magick $E/raw_limits.png $R -draw "rectangle 3,117 334,131" -write mpr:a +delete \( mpr:a -crop 420x32+0+42 +repage \) $(g 420) \( mpr:a -crop 420x17+0+116 +repage \) -append $I/s34b_x2_first.png
