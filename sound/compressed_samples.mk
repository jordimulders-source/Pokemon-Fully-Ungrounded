# Muzieksamples die als DPCM (4 bit, ±halve grootte) in de ROM gaan. Sinds 22 dec leeg: onze eigen muziek staat helemaal
# ongecomprimeerd in de ROM (Jordi: "dan is zonder compressie beter"); het scheelde maar 71 KB (fu_) en 43 KB (kc_).
# Toch weer iets comprimeren: namen zonder .wav, map grounded/. De HQ-mixer (src/m4a_hq_mixer.s) speelt ze af (MODE_COMP).
COMPRESSED_SAMPLES :=

COMPRESSED_SAMPLE_BINS := $(patsubst %,sound/direct_sound_samples/grounded/%.bin,$(COMPRESSED_SAMPLES))
$(COMPRESSED_SAMPLE_BINS): sound/%.bin: sound/%.wav sound/compressed_samples.mk
	$(WAV2AGB) -b -c $< $@

# Zonder deze regel bouwt make het geluid niet opnieuw als alleen deze lijst wijzigt (de .bin's zijn tussenbestanden)
$(DATA_ASM_BUILDDIR)/sound_data.o: sound/compressed_samples.mk
