@ Due to the way mks4agb (Nintendo's tool) works, key split table labels can
@ appear before the actual start of the key split table data. If you look at
@ the first keysplit table (keysplit_piano), you'll notice it's offset backwards
@ by 36 bytes. This is because the key split tables don't map instruments
@ for the entire note range (0-127)--they only map subsets, and the upper
@ and lower ranges aren't necessarily 0 or 127.
@
@ For example if a key split table maps an note range of 10-20, then the key
@ split table label will be offset 10 bytes before the actual key split data
@ begins. Therefore, the notes naturally map to the key split table without
@ any extra offset calculation.

keysplit piano, 36
	split 0, 55
	split 1, 70
	split 2, 91
	split 3, 108

keysplit strings, 36
	split 0, 69
	split 1, 81
	split 2, 108

keysplit trumpet, 36
	split 0, 66
	split 1, 84
	split 2, 108

keysplit tuba, 24
	split 0, 42
	split 1, 108

keysplit french_horn, 36
	split 0, 66
	split 1, 108

keysplit fu_s66, 0
	split 0, 66
	split 1, 127

keysplit fu_s58, 0
	split 0, 58
	split 1, 127

keysplit fu_s70, 0
	split 0, 70
	split 1, 127

keysplit fu_s61, 0
	split 0, 61
	split 1, 127

keysplit fu_s75, 0
	split 0, 75
	split 1, 127

keysplit fu_s73, 0
	split 0, 73
	split 1, 127

keysplit fu_s71, 0
	split 0, 71
	split 1, 127

keysplit fu_s59, 0
	split 0, 59
	split 1, 127

keysplit fu_s56, 0
	split 0, 56
	split 1, 127

keysplit fu_s68, 0
	split 0, 68
	split 1, 127

keysplit fu_dada7, 0
	split 0, 60
	split 1, 62
	split 2, 65
	split 3, 69
	split 4, 72
	split 5, 75
	split 6, 127

keysplit fu_dada6, 0
	split 0, 68
	split 1, 72
	split 2, 75
	split 3, 78
	split 4, 81
	split 5, 127
