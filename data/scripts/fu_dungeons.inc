@ De dungeons van Sielo (src/fu_dungeons.c, docs/concept/kaarten/dungeons/README.md)
FuDungeon_EventScript_Action::
	lockall
	special FuDungeon_DoAction
	waitstate
	releaseall
	end

FuDungeon_EventScript_NoSpores::
	msgbox FuDungeon_Text_NoSpores, MSGBOX_SIGN
	end

FuDungeon_EventScript_FoundSpore::
	lockall
	playfanfare MUS_OBTAIN_ITEM
	message FuDungeon_Text_FoundSpore
	waitmessage
	waitfanfare
	waitbuttonpress
	closemessage
	releaseall
	end

FuDungeon_EventScript_ChannelFull::
	msgbox FuDungeon_Text_ChannelFull, MSGBOX_SIGN
	end

FuDungeon_Text_NoSpores:
	.string "You have no spores left.\p"
	.string "Pick a grown mushroom and you get\n"
	.string "its spore back.$"

FuDungeon_Text_FoundSpore:
	.string "{PLAYER} found a glowing spore!\p"
	.string "Spores you can plant right now: {STR_VAR_1}.$"

FuDungeon_Text_ChannelFull:
	.string "The water is already full of ice here.\n"
	.string "Another block has nowhere to go.$"
