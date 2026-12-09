# Graph Report - graphify-scope-edopro  (2026-12-08)

## Corpus Check
- Large corpus: 332 files · ~2,227,161 words. Semantic extraction will be expensive (many Claude tokens). Consider running on a subfolder.

## Summary
- 10205 nodes · 29130 edges · 281 communities (231 shown, 50 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 855 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Community 0
- Community 1
- Community 2
- Community 3
- Community 4
- Community 5
- Community 6
- Community 7
- Community 8
- Community 9
- Community 10
- Community 11
- Community 12
- Community 13
- Community 14
- Community 15
- Community 16
- Community 17
- Community 18
- Community 19
- Community 20
- Community 21
- Community 22
- Community 23
- Community 24
- Community 25
- Community 26
- Community 27
- Community 28
- Community 29
- Community 30
- Community 31
- Community 32
- Community 33
- Community 34
- Community 35
- Community 36
- Community 37
- Community 38
- Community 39
- Community 40
- Community 41
- Community 42
- Community 43
- Community 44
- Community 45
- Community 46
- Community 47
- Community 48
- Community 49
- Community 50
- Community 51
- Community 52
- Community 53
- Community 54
- Community 55
- Community 56
- Community 57
- Community 58
- Community 59
- Community 60
- Community 61
- Community 62
- Community 63
- Community 64
- Community 65
- Community 66
- Community 67
- Community 68
- Community 69
- Community 70
- Community 71
- Community 72
- Community 73
- Community 74
- Community 75
- Community 76
- Community 77
- Community 78
- Community 79
- Community 80
- Community 81
- Community 82
- Community 83
- Community 84
- Community 85
- Community 86
- Community 87
- Community 88
- Community 89
- Community 90
- Community 91
- Community 92
- Community 93
- Community 94
- Community 95
- Community 96
- Community 97
- Community 98
- Community 99
- Community 100
- Community 101
- Community 102
- Community 103
- Community 104
- Community 105
- Community 106
- Community 107
- Community 108
- Community 109
- Community 110
- Community 111
- Community 112
- Community 113
- Community 114
- Community 115
- Community 116
- Community 117
- Community 118
- Community 119
- Community 120
- Community 121
- Community 122
- Community 123
- Community 124
- Community 125
- Community 126
- Community 127
- Community 128
- Community 129
- Community 130
- Community 131
- Community 132
- Community 133
- Community 134
- Community 135
- Community 136
- Community 137
- Community 138
- Community 139
- Community 140
- Community 141
- Community 142
- Community 143
- Community 144
- Community 145
- Community 146
- Community 147
- Community 148
- Community 149
- Community 150
- Community 151
- Community 152
- Community 153
- Community 154
- Community 155
- Community 156
- Community 157
- Community 158
- Community 159
- Community 160
- Community 161
- Community 162
- Community 163
- Community 164
- Community 165
- Community 166
- Community 167
- Community 168
- Community 169
- Community 170
- Community 171
- Community 172
- Community 173
- Community 174
- Community 175
- Community 176
- Community 177
- Community 178
- Community 179
- Community 180
- Community 181
- Community 182
- Community 183
- Community 184
- Community 185
- Community 186
- Community 187
- Community 188
- Community 189
- Community 190
- Community 191
- Community 192
- Community 193
- Community 194
- Community 195
- Community 196
- Community 197
- Community 198
- Community 200
- Community 201
- Community 202
- Community 203
- Community 204
- Community 205
- Community 206
- Community 207
- Community 208
- Community 209
- Community 210
- Community 211
- Community 212
- Community 213
- Community 214
- Community 215
- Community 216
- Community 217
- Community 218
- Community 219
- Community 220
- Community 221
- Community 222
- Community 223
- Community 224
- Community 225
- Community 227
- Community 228
- Community 229
- Community 230
- Community 231
- Community 232
- Community 233
- Community 234
- Community 235
- Community 236
- Community 237
- Community 238
- Community 240
- Community 241
- Community 242
- Community 243
- Community 244
- Community 245
- Community 246
- Community 247
- Community 248
- Community 249
- Community 250
- Community 251
- Community 252
- Community 253
- Community 265
- Community 266
- Community 267
- Community 268
- Community 269
- Community 270
- Community 271
- Community 272
- Community 273
- Community 274
- Community 275
- Community 276

## God Nodes (most connected - your core abstractions)
1. `ma_uint64` - 652 edges
2. `ma_uint32` - 550 edges
3. `ma_result` - 530 edges
4. `Game` - 270 edges
5. `GUI` - 268 edges
6. `ma_allocation_callbacks` - 254 edges
7. `ma_device` - 186 edges
8. `ma_context` - 165 edges
9. `wchar_t` - 156 edges
10. `ma_bool32` - 146 edges

## Surprising Connections (you probably didn't know these)
- `___write()` --references--> `wchar_t`  [EXTRACTED]
  overwrites-mingw/overwrites.cpp → gframe/SoundBackends/miniaudio/miniaudio.h
- `internalimpGetVersionExW()` --calls--> `SetLastError()`  [INFERRED]
  overwrites/overwrites.cpp → gframe/utils.cpp
- `GetRealOSVersion()` --calls--> `IsUnderKernelex()`  [INFERRED]
  overwrites/overwrites.cpp → overwrites-mingw/overwrites.cpp
- `install.sh (Linux installer)` --installs--> `EDOPro Client`  [EXTRACTED]
  install.sh → README.md
- `Premake5 build system` --builds--> `EDOPro Client`  [EXTRACTED]
  premake5.lua → README.md

## Import Cycles
- None detected.

## Communities (281 total, 50 thin omitted)

### Community 0 - "Community 0"
Cohesion: 0.01
Nodes (268): GUI, ACTION_ACKNOWLEDGE_HOST, ACTION_SHOW_CHANGELOG, ACTION_UPDATE_PROMPT, ATK0_VS_ATK0, ATTACK_REPLAY_STORE, BATTLE_6_STEP, BUTTON_ANCARD_OK (+260 more)

### Community 1 - "Community 1"
Cohesion: 0.02
Nodes (166): ma_AAudioStream_t, ma_AAudioStreamBuilder_t, ma_add_native_data_format_to_device_info_from_WAVEFORMATEX(), ma_audio_buffer_ref__data_source_on_read(), ma_audio_buffer_ref_read_pcm_frames(), ma_biquad_coefficient, _ma_channel_position, ma_context_enumerate_devices_callback__dsound() (+158 more)

### Community 2 - "Community 2"
Cohesion: 0.02
Nodes (182): EMSCRIPTEN_KEEPALIVE ma_device__on_notification_unlocked(), EMSCRIPTEN_KEEPALIVE ma_device_process_pcm_frames_capture__webaudio(), EMSCRIPTEN_KEEPALIVE ma_device_process_pcm_frames_playback__webaudio(), ma_bool8, ma_buffer_queue_callback_capture__opensl_android(), ma_buffer_queue_callback_playback__opensl_android(), ma_calculate_buffer_size_in_frames_from_descriptor(), ma_calculate_buffer_size_in_frames_from_milliseconds() (+174 more)

### Community 3 - "Community 3"
Cohesion: 0.02
Nodes (71): Address, AF, INET, INET6, UNK, buffer, family, Address::Address() (+63 more)

### Community 4 - "Community 4"
Cohesion: 0.03
Nodes (173): EMSCRIPTEN_KEEPALIVE ma_free_emscripten(), EMSCRIPTEN_KEEPALIVE ma_malloc_emscripten(), ma_aligned_free(), ma_aligned_malloc(), ma_allocation_callbacks, ma_allocation_callbacks_init_copy(), ma_allocation_callbacks_init_default(), ma_allocation_callbacks ma_dr_wav_copy_allocation_callbacks_or_defaults() (+165 more)

### Community 5 - "Community 5"
Cohesion: 0.02
Nodes (180): ma_audio_buffer, ma_audio_buffer_alloc_and_init(), ma_audio_buffer_at_end(), ma_audio_buffer_config, ma_audio_buffer_get_available_frames(), ma_audio_buffer_get_cursor_in_pcm_frames(), ma_audio_buffer_get_length_in_pcm_frames(), ma_audio_buffer_init() (+172 more)

### Community 6 - "Community 6"
Cohesion: 0.02
Nodes (170): float32x4_t ma_mix_f32_fast__neon(), ma_atomic_compare_and_swap_16(), ma_atomic_compare_and_swap_32(), ma_atomic_compare_and_swap_64(), ma_atomic_compare_and_swap_8(), ma_atomic_compare_and_swap_f32(), ma_atomic_compare_and_swap_f64(), ma_atomic_compare_and_swap_ptr() (+162 more)

### Community 7 - "Community 7"
Cohesion: 0.02
Nodes (101): IsDifferent(), ChainInfo, chain_card, chain_pos, code, controler, desc, location (+93 more)

### Community 8 - "Community 8"
Cohesion: 0.02
Nodes (78): pathIsUri(), DataHandler, configs, DataHandler::DataHandler(), dataManager, deckManager, filesystem, gitManager (+70 more)

### Community 9 - "Community 9"
Cohesion: 0.04
Nodes (166): ma_apply_volume_factor_s24(), ma_copy_and_apply_volume_factor_s24(), ma_dr_wav_aiff_extented_to_s64(), ma_dr_wav__bswap64(), ma_dr_wav__bswap_s64(), ma_dr_wav__bswap_samples(), ma_dr_wav__bswap_samples_f32(), ma_dr_wav__bswap_samples_s16() (+158 more)

### Community 10 - "Community 10"
Cohesion: 0.03
Nodes (155): ma_audio_buffer_ref__data_source_on_get_cursor(), ma_audio_buffer_ref__data_source_on_get_length(), ma_AVAudioSessionPortDescription_to_device_info(), ma_close_stream__aaudio(), ma_construct_device_id__audio4(), ma_context, ma_context_add_data_format_ex__opensl(), ma_context_add_data_format__opensl() (+147 more)

### Community 11 - "Community 11"
Cohesion: 0.02
Nodes (62): EnvironmentLinker, m_toDelete, getOverrideColor(), IGUISpriteBank, ITexture, IVideoDriver, IGUIEnvironment, Duel (+54 more)

### Community 12 - "Community 12"
Cohesion: 0.01
Nodes (121): CorePtr, Game::DrawCard(), Game::HideElement(), Game::PopupElement(), Game::ShowElement(), CGUISkinSystem, CGUITTFont, Game::CloseDuelWindow() (+113 more)

### Community 13 - "Community 13"
Cohesion: 0.03
Nodes (138): ma_audio_buffer_ref__data_source_on_get_data_format(), ma_best_format_from_fd__audio4(), ma_biquad_config ma_biquad_config_init(), ma_bpf2_config ma_bpf2_config_init(), ma_bpf_config ma_bpf_config_init(), ma_calculate_channel_position_rectangular_weight(), ma_channel, ma_channel_conversion_path (+130 more)

### Community 14 - "Community 14"
Cohesion: 0.03
Nodes (134): ma_apply_volume_factor_pcm_frames(), ma_apply_volume_factor_pcm_frames_f32(), ma_apply_volume_factor_pcm_frames_s24(), ma_apply_volume_factor_pcm_frames_s32(), ma_apply_volume_factor_s32(), ma_channel_map_apply_shuffle_table(), ma_channel_map_apply_shuffle_table_f32(), ma_channel_map_apply_shuffle_table_s16() (+126 more)

### Community 15 - "Community 15"
Cohesion: 0.03
Nodes (107): ma_biquad, ma_biquad_config, ma_biquad_get_heap_layout(), ma_biquad_get_heap_size(), ma_biquad_get_latency(), ma_biquad_init(), ma_biquad_init_preallocated(), ma_biquad_node_init() (+99 more)

### Community 16 - "Community 16"
Cohesion: 0.03
Nodes (105): ma_completion_handler_uwp, hEvent, lpVtbl, ma_completion_handler_uwp_uninit(), ma_completion_handler_uwp_wait(), ma_context_enumerate_devices_by_type__wasapi(), ma_context_get_default_device_id_from_IMMDeviceEnumerator__wasapi(), ma_context_get_default_device_id__wasapi() (+97 more)

### Community 17 - "Community 17"
Cohesion: 0.05
Nodes (115): ma_apply_volume_factor_pcm_frames_u8(), ma_apply_volume_factor_u8(), ma_bool32, ma_copy_and_apply_volume_factor_pcm_frames_u8(), ma_copy_and_apply_volume_factor_u8(), ma_dr_flac__calculate_prediction_32(), ma_dr_flac__calculate_prediction_64(), ma_dr_flac_crc16_bytes() (+107 more)

### Community 18 - "Community 18"
Cohesion: 0.05
Nodes (123): ma_copy_memory_64(), ma_cpuid(), ma_dither_f32(), ma_dither_f32_rectangle(), ma_dither_f32_triangle(), ma_dither_mode, ma_dither_s32(), ma_has_avx() (+115 more)

### Community 19 - "Community 19"
Cohesion: 0.03
Nodes (38): setTextToClipboard(), BufferIO, isUtf16, DuelPtr, BuildProjectionMatrix(), GameConfig, BoolMaybeUndefined, configs (+30 more)

### Community 20 - "Community 20"
Cohesion: 0.04
Nodes (108): ma_atomic_vec3f, ma_atomic_vec3f_get(), ma_atomic_vec3f_init(), ma_atomic_vec3f_set(), ma_attenuation_inverse(), ma_attenuation_linear(), ma_attenuation_model, ma_attenuation_model ma_sound_group_get_attenuation_model() (+100 more)

### Community 21 - "Community 21"
Cohesion: 0.04
Nodes (96): ma_async_notification_event_init(), ma_async_notification_event__on_signal(), ma_async_notification_event_signal(), ma_async_notification_event_uninit(), ma_async_notification_event_wait(), ma_close_streams__aaudio(), ma_completion_handler_uwp_init(), ma_context_enumerate_devices() (+88 more)

### Community 22 - "Community 22"
Cohesion: 0.02
Nodes (59): Host, address, port, DuelClient, analyzeMutex, answered, client_base, client_bev (+51 more)

### Community 23 - "Community 23"
Cohesion: 0.03
Nodes (53): CGUICustomText, animationStep, animationWaitEnd, animationWaitStart, Background, BGColor, Border, BrokenText (+45 more)

### Community 24 - "Community 24"
Cohesion: 0.04
Nodes (46): base64_decode(), base64_encode(), base64_encode_mime(), base64_encode_pem(), encode_with_line_breaks(), insert_linebreaks(), Option, argument (+38 more)

### Community 25 - "Community 25"
Cohesion: 0.03
Nodes (72): ma_attenuation_model ma_sound_get_attenuation_model(), ma_engine_get_listener_count(), ma_engine_node_process_pcm_frames__sound(), ma_node_set_state(), ma_node_set_state_time(), ma_pan_mode ma_sound_get_pan_mode(), ma_positioning ma_sound_get_positioning(), ma_sound (+64 more)

### Community 26 - "Community 26"
Cohesion: 0.04
Nodes (35): CGUIImageButton, ButtonSprites, CGUIImageButton::CGUIImageButton(), ClickShiftState, ClickTime, DrawBorder, CGUIImageButton::drawSprite(), FocusTime (+27 more)

### Community 27 - "Community 27"
Cohesion: 0.05
Nodes (39): Replay::Read(), ExtendedReplayHeader, base, header_version, latest_header_version, seed, IsReplayValid(), Replay (+31 more)

### Community 28 - "Community 28"
Cohesion: 0.07
Nodes (28): GenericDuel::EndDuel(), GenericDuel::Process(), GenericDuel::ResendToAll(), GenericDuel, best_of, cur_player, grace_period, hand_result (+20 more)

### Community 29 - "Community 29"
Cohesion: 0.02
Nodes (85): CGUIImageButton, game_field_elements, btnActivate, btnANCardOK, btnANNumberOK, btnAttack, btnBP, btnCancelOrFinish (+77 more)

### Community 30 - "Community 30"
Cohesion: 0.03
Nodes (78): SettingsWindow, btnFPSCap, btnReloadSkin, btnRestart, cbAudioBackend, cbCoreLogOutput, cbCurrentLocale, cbCurrentSkin (+70 more)

### Community 31 - "Community 31"
Cohesion: 0.05
Nodes (67): ma_dr_mp3__accumulate_running_pcm_frame_count(), ma_dr_mp3_bind_seek_table(), ma_dr_mp3_bs_get_bits(), ma_dr_mp3_bs_init(), ma_dr_mp3_calculate_seek_points(), ma_dr_mp3_clip_int16_arm(), ma_dr_mp3_decode_next_frame_ex(), ma_dr_mp3_decode_next_frame_ex__callbacks() (+59 more)

### Community 32 - "Community 32"
Cohesion: 0.04
Nodes (47): CardDataC, DeckBuilder::ClearDeck(), DeckBuilder::ClearFilter(), DeckBuilder::ClearSearch(), DeckBuilder::FiltersChanged(), DeckBuilder::GetHoveredCard(), DeckBuilder::SortList(), DeckBuilder (+39 more)

### Community 33 - "Community 33"
Cohesion: 0.03
Nodes (70): stb_vorbis, A, acc, B, bit_reverse, blocksize, blocksize_0, blocksize_1 (+62 more)

### Community 34 - "Community 34"
Cohesion: 0.03
Nodes (67): ClientCard, alias, aniFrame, atkstring, attack, attribute, base_attack, base_defense (+59 more)

### Community 35 - "Community 35"
Cohesion: 0.05
Nodes (74): ma_apply_volume_factor_pcm_frames_s16(), ma_apply_volume_factor_s16(), ma_apply_volume_unclipped_f32(), ma_apply_volume_unclipped_s16(), ma_apply_volume_unclipped_s24(), ma_apply_volume_unclipped_s32(), ma_apply_volume_unclipped_u8(), ma_biquad_process_pcm_frame_s16() (+66 more)

### Community 36 - "Community 36"
Cohesion: 0.04
Nodes (59): ma_channel_id_to_ma__win32(), ma_channel_id_to_win32(), ma_channel_map_to_channel_mask__win32(), ma_channel_mask_to_channel_map__win32(), ma_device_data_loop__dsound(), ma_device_uninit__dsound(), ma_formats_flags_to_WAVEFORMATEX__winmm(), ma_get_best_info_from_formats_flags__winmm() (+51 more)

### Community 37 - "Community 37"
Cohesion: 0.08
Nodes (66): ma_data_source_base, ma_decode_file(), ma_decode_from_vfs(), ma_decode_memory(), ma_decoder, allocationCallbacks, ma_decoder_config ma_decoder_config_init_copy(), converter (+58 more)

### Community 38 - "Community 38"
Cohesion: 0.03
Nodes (21): CGUITab, BackColor, DrawBackground, _IRR_OVERRIDE_, OverrideTextColorEnabled, TextColor, CGUITabControl, ActiveTabIndex (+13 more)

### Community 39 - "Community 39"
Cohesion: 0.04
Nodes (61): ma_data_source_set_loop_point_in_pcm_frames(), ma_engine, allocationCallbacks, defaultVolumeSmoothTimeInPCMFrames, gainSmoothTimeInFrames, ma_engine_get_endpoint(), ma_engine_get_gain_db(), ma_engine_get_time() (+53 more)

### Community 40 - "Community 40"
Cohesion: 0.08
Nodes (10): CGUIProgressBar::draw(), CImageGUISkin, CImageGUISkin::CImageGUISkin(), Config, custom_colors, FallbackSkin, properties, VideoDriver (+2 more)

### Community 41 - "Community 41"
Cohesion: 0.03
Nodes (64): deck_edit_page_elements, btnCategoryOK, btnClearDeck, btnClearFilter, btnDeleteDeck, btnEffectFilter, btnHandTest, btnHandTestSettings (+56 more)

### Community 42 - "Community 42"
Cohesion: 0.07
Nodes (19): DataManager, cards, _counterStrings, cur_database, indexes, irrvfs, locales, mapped_ids (+11 more)

### Community 43 - "Community 43"
Cohesion: 0.07
Nodes (60): ma_android_sdk_version(), ma_backend_callbacks, ma_context_config, allocationCallbacks, alsa, coreaudio, custom, dsound (+52 more)

### Community 44 - "Community 44"
Cohesion: 0.04
Nodes (29): ClientUpdater, downloaded, DownloadInfo, md5, name, url, downloading, failed (+21 more)

### Community 45 - "Community 45"
Cohesion: 0.08
Nodes (59): ma_biquad_node_process_pcm_frames(), ma_bpf_node_process_pcm_frames(), ma_data_source_node_process_pcm_frames(), ma_delay_node_process_pcm_frames(), ma_engine_read_pcm_frames(), ma_hishelf_node_process_pcm_frames(), ma_loshelf_node_process_pcm_frames(), ma_lpf_node_process_pcm_frames() (+51 more)

### Community 46 - "Community 46"
Cohesion: 0.05
Nodes (39): loc_info, controler, location, position, sequence, Query, alias, attack (+31 more)

### Community 47 - "Community 47"
Cohesion: 0.06
Nodes (15): DrawShadowText(), DrawShadowTextPos(), Game::DrawBackImage(), Game::DrawLinkedZones(), Game::DrawPendScale(), Game::DrawSelectionLine(), Game::DrawStackIndicator(), Game::DrawStatus() (+7 more)

### Community 48 - "Community 48"
Cohesion: 0.07
Nodes (25): CGUICustomComboBox, ActiveFont, CGUICustomComboBox::CGUICustomComboBox(), CGUICustomComboBox::clear(), CGUICustomComboBox::draw(), HAlign, HasFocus, _IRR_OVERRIDE_ (+17 more)

### Community 49 - "Community 49"
Cohesion: 0.04
Nodes (39): curl_payload, header, header_written, stream, GetExtension(), headerType, JPG_FILE, PNG_FILE (+31 more)

### Community 50 - "Community 50"
Cohesion: 0.09
Nodes (45): BoolInt, Backward(), CheckErrors(), Flush(), GetOptimum(), GetOptimumFast(), GetPrice_PureRep(), LenEnc_Encode() (+37 more)

### Community 51 - "Community 51"
Cohesion: 0.04
Nodes (19): CGUIListBox, AutoScroll, DrawBack, Font, HighlightWhenNotFocused, IconBank, _IRR_OVERRIDE_, ItemHeight (+11 more)

### Community 52 - "Community 52"
Cohesion: 0.05
Nodes (19): NetServer, broadcast_ev, duel_mode, last_sent, listener, net_evbase, net_server_read, net_server_write (+11 more)

### Community 53 - "Community 53"
Cohesion: 0.07
Nodes (49): ma_apply_volume_factor_f32(), ma_copy_and_apply_volume_factor_f32(), ma_engine_get_channels(), ma_engine_get_sample_rate(), ma_engine_node_base_node_config_init(), ma_engine_node_get_heap_layout(), ma_engine_node_get_heap_size(), ma_engine_node_init() (+41 more)

### Community 54 - "Community 54"
Cohesion: 0.05
Nodes (30): CGUITTFont, batch_load_size, c_faces, c_library, Device, Driver, Environment, fallback (+22 more)

### Community 55 - "Community 55"
Cohesion: 0.04
Nodes (40): Materials, c2d, iArrow, iRectangle, mATK, mBackLine, mCard, mLinkedField (+32 more)

### Community 56 - "Community 56"
Cohesion: 0.10
Nodes (16): CXMLRegistry, currentContext, CXMLRegistry::CXMLRegistry(), fileSystem, registry, IFileSystem, IGUITreeView, ma_copy_string_w() (+8 more)

### Community 57 - "Community 57"
Cohesion: 0.06
Nodes (19): CCursorControl, ActiveIcon, ActiveIconStartTime, BorderX, BorderY, CursorFrameW32, IconHW, CursorPos (+11 more)

### Community 58 - "Community 58"
Cohesion: 0.04
Nodes (48): CGUIWindowedTabControl, host_creation_panel_elements, btnHostCancel, btnHostConfirm, btnRelayMode, btnRuleCards, btnRulesOK, cbDuelRule (+40 more)

### Community 59 - "Community 59"
Cohesion: 0.10
Nodes (44): ma_decoder_uninit(), ma_hash_string_32(), ma_job_process__resource_manager__load_data_buffer_node(), ma_resource_manager, config, ma_resource_manager_data_buffer_bst_lock(), ma_resource_manager_data_buffer_bst_unlock(), ma_resource_manager_data_buffer_init_ex_internal() (+36 more)

### Community 60 - "Community 60"
Cohesion: 0.04
Nodes (45): CGUIFileSelectListBox, host_panel_elements, btnHostPrepCancel, btnHostPrepDuelist, btnHostPrepKick, btnHostPrepNotReady, btnHostPrepOB, btnHostPrepReady (+37 more)

### Community 61 - "Community 61"
Cohesion: 0.04
Nodes (13): CGUITabControl, ActiveTab, Border, CurrentScrollTabIndex, DownButton, FillBackground, ScrollControl, TabExtraWidth (+5 more)

### Community 62 - "Community 62"
Cohesion: 0.07
Nodes (16): CGUIProgressBar, CGUISkinSystem, device, fs, loaded_skin, registry, skinsList, skinsPath (+8 more)

### Community 63 - "Community 63"
Cohesion: 0.06
Nodes (26): Duel, core, ScriptReaderPayload, duel, ogPayload, thiz, ReplayMode::OldReplayAnalyze(), ReplayMode::ReplayRefresh() (+18 more)

### Community 64 - "Community 64"
Cohesion: 0.08
Nodes (26): android_app, android_main(), cleanupAndroid(), createFolderUri(), deleteFileUri(), displayKeyboard(), findClass(), GetExtraParameters() (+18 more)

### Community 65 - "Community 65"
Cohesion: 0.05
Nodes (27): ImageManager::ResetTextures(), ImageManager, cv_clear, cv_load, device, driver, g_imgCache, g_txrCache (+19 more)

### Community 66 - "Community 66"
Cohesion: 0.04
Nodes (8): CFileSystem, ArchiveLoader, FileArchives, FileSystemType, WorkingDirectory, CMountPointReader, CPakReader, CZipReader

### Community 67 - "Community 67"
Cohesion: 0.09
Nodes (43): ma_duplex_rb_init(), ma_pcm_rb_acquire_read(), ma_pcm_rb_acquire_write(), ma_pcm_rb_available_read(), ma_pcm_rb_available_write(), ma_pcm_rb_commit_read(), ma_pcm_rb_commit_write(), ma_pcm_rb_get_bpf() (+35 more)

### Community 68 - "Community 68"
Cohesion: 0.05
Nodes (22): enable_if_t, get(), Name(), private_access, private_access<                                          \
          PRIVATE_ACCESS_DETAIL_CONCATENATE(Alias_, Tag) (PtrTypeKind),        \
          &Class::Name, Tag>, remove_reference_t, Tag, curl_easy_setopt_int() (+14 more)

### Community 69 - "Community 69"
Cohesion: 0.12
Nodes (37): UInt32, Bt2_MatchFinder_GetMatches(), Bt2_MatchFinder_Skip(), Bt3_MatchFinder_GetMatches(), Bt3_MatchFinder_Skip(), Bt3Zip_MatchFinder_GetMatches(), Bt3Zip_MatchFinder_Skip(), Bt4_MatchFinder_GetMatches() (+29 more)

### Community 70 - "Community 70"
Cohesion: 0.05
Nodes (8): CFileSystem, ArchiveLoader, FileArchives, FileSystemType, WorkingDirectory, CMountPointReader, CPakReader, CZipReader

### Community 71 - "Community 71"
Cohesion: 0.08
Nodes (41): ma_channel_converter_config_init_from_data_converter_config(), ma_data_converter_config, ma_data_converter_config_get_mid_format(), ma_data_converter_config_is_resampler_required(), ma_data_converter_get_heap_layout(), ma_data_converter_get_heap_size(), ma_data_converter_init_preallocated(), ma_linear_resampler (+33 more)

### Community 72 - "Community 72"
Cohesion: 0.13
Nodes (40): ma_decoder__preinit_vfs(), ma_decoder__preinit_vfs_w(), ma_default_vfs_close(), ma_default_vfs_close__stdio(), ma_default_vfs_close__win32(), ma_default_vfs__get_open_settings_win32(), ma_default_vfs_info(), ma_default_vfs_info__stdio() (+32 more)

### Community 73 - "Community 73"
Cohesion: 0.10
Nodes (9): toUTF32(), uchar16_t, ustring16, _ustring16_const_iterator, is_utf32, pos, ref, UTF16_HI_SURROGATE (+1 more)

### Community 74 - "Community 74"
Cohesion: 0.07
Nodes (22): WritePayload, md5context, outbuffer, outstream, calculateMD5(), calculateSHA256(), MD5Context::final(), CryptoContext (+14 more)

### Community 75 - "Community 75"
Cohesion: 0.05
Nodes (28): CGUICustomTable, ActiveTab, CellHeightPadding, CellWidthPadding, Clip, Columns, CurrentOrdering, CurrentResizedColumn (+20 more)

### Community 76 - "Community 76"
Cohesion: 0.07
Nodes (18): JWrapper::ProcessEvents(), IrrlichtDevice, JWrapper, Axis, Buttons, JWrapper::JWrapper(), _SDL_GameController, SDL_GameController (+10 more)

### Community 77 - "Community 77"
Cohesion: 0.09
Nodes (33): ma_device_job_thread_next(), ma_device_job_thread_post(), ma_device_job_thread_uninit(), ma_engine_node_uninit(), ma_engine_play_sound(), ma_engine_play_sound_ex(), ma_engine_uninit(), ma_ffs_32() (+25 more)

### Community 78 - "Community 78"
Cohesion: 0.12
Nodes (33): ma_dr_flac__be2host_16(), ma_dr_flac__be2host_32(), ma_dr_flac__be2host_64(), ma_dr_flac__decode_block_header(), ma_dr_flac__init_from_info(), ma_dr_flac__init_private(), ma_dr_flac__init_private__native(), ma_dr_flac__init_private__ogg() (+25 more)

### Community 79 - "Community 79"
Cohesion: 0.08
Nodes (24): IGUIButton, IGUICheckBox, IGUIComboBox, IGUIStaticText, IGUIWindow, WindBotPanel, bots, btnAdd (+16 more)

### Community 80 - "Community 80"
Cohesion: 0.08
Nodes (32): compute_samples(), compute_stereo_samples(), compute_window(), convert_channels_short_interleaved(), convert_samples_short(), copy_samples(), crc32_init(), dct_iv_slow() (+24 more)

### Community 81 - "Community 81"
Cohesion: 0.07
Nodes (17): SoundThreadedBackend::MusicPlaying(), SoundThreadedBackend::StopMusic(), SoundThreadedBackend::StopSounds(), SoundThreadedBackend::Tick(), SoundThreadedBackend, m_ActionCondVar, m_ActionMutex, m_Actions (+9 more)

### Community 82 - "Community 82"
Cohesion: 0.05
Nodes (29): CGUIFileSelectListBox, AutoScroll, BaseIsRoot, basePath, curRelPath, DrawBack, filter, filtered_extensions (+21 more)

### Community 83 - "Community 83"
Cohesion: 0.10
Nodes (15): CXMLNode::listNodeChildren(), CXMLNode::listNonNodeChildren(), CXMLNode, children, name, parent, type, value (+7 more)

### Community 84 - "Community 84"
Cohesion: 0.05
Nodes (36): DuelInfo, best_of, checkRematch, compat_mode, curMsg, current_player, duel_field, duel_params (+28 more)

### Community 85 - "Community 85"
Cohesion: 0.15
Nodes (30): ma_dr_wav_buffer_reader_init(), ma_dr_wav_buffer_reader_ptr(), ma_dr_wav_buffer_reader_read(), ma_dr_wav_buffer_reader_read_u16(), ma_dr_wav_buffer_reader_read_u32(), ma_dr_wav_buffer_reader_seek(), ma_dr_wav_bytes_to_f32(), ma_dr_wav_bytes_to_s32() (+22 more)

### Community 86 - "Community 86"
Cohesion: 0.08
Nodes (18): c_mode_to_java(), fileopen(), FileStream::FileStream(), make_mdstring(), Filebuf, m_fd, FileMode, cmode (+10 more)

### Community 87 - "Community 87"
Cohesion: 0.06
Nodes (32): IGUISpriteBank, ITexture, IVideoDriver, SImageGUIElementStyle, Color, DstBorder, SBorder, Bottom (+24 more)

### Community 88 - "Community 88"
Cohesion: 0.07
Nodes (6): Game::Initialize(), Game::PopulateGameHostWindows(), Game::PopulateSettingsWindow(), Game::ReloadElementsStrings(), Game::UpdateDuelParam(), Game::LoadCoreFromRepos()

### Community 89 - "Community 89"
Cohesion: 0.08
Nodes (10): CGUITTFont::CGUITTFont(), CloseFTStream(), CGUITTFont::clearGlyphPages(), CGUITTFont::update_glyph_pages(), SGUITTFace, IGUIEnvironment, OpenFileStreamFont(), OpenMemoryStreamFont() (+2 more)

### Community 90 - "Community 90"
Cohesion: 0.09
Nodes (30): ma_debug_fill_pcm_frames_with_sine_wave(), ma_pcm_sample_f32_to_s16(), ma_pulsewave_init(), ma_pulsewave_read_pcm_frames(), ma_pulsewave_seek_to_pcm_frame(), ma_pulsewave_set_amplitude(), ma_pulsewave_set_duty_cycle(), ma_pulsewave_set_frequency() (+22 more)

### Community 91 - "Community 91"
Cohesion: 0.07
Nodes (27): CardDataC, alias, attack, attribute, CARD_ARTWORK_VERSIONS_OFFSET, category, code, defense (+19 more)

### Community 92 - "Community 92"
Cohesion: 0.12
Nodes (32): ma_expd(), ma_hpf, ma_hpf1, ma_hpf1_config, ma_hpf1_get_heap_layout(), ma_hpf1_get_heap_size(), ma_hpf1_get_latency(), ma_hpf1_init() (+24 more)

### Community 93 - "Community 93"
Cohesion: 0.19
Nodes (26): Byte, ICompressProgress, SizeT, SRes, LZMA_DECODE_REAL(), LzmaDec_Allocate(), LzmaDec_AllocateProbs(), LzmaDec_AllocateProbs2() (+18 more)

### Community 94 - "Community 94"
Cohesion: 0.11
Nodes (8): CGUICustomTable::getHorizontalScrollBar(), CGUICustomTable::getVerticalScrollBar(), CGUICustomTable::checkScrollbars(), CGUICustomTable::clear(), CGUICustomTable::clearRows(), CGUICustomTable::draw(), CGUICustomTable::hasResizableColumns(), CGUICustomTable::refreshControls()

### Community 95 - "Community 95"
Cohesion: 0.18
Nodes (32): capture_pattern(), codebook_decode(), codebook_decode_deinterleave_repeat(), codebook_decode_start(), codebook_decode_step(), compute_twiddle_factors(), decode_residue(), error() (+24 more)

### Community 96 - "Community 96"
Cohesion: 0.10
Nodes (12): SoundMixer3Base, SoundMixer3Base, KillSwitch(), SoundMixer3, cached_sounds, cur_music, loop_properties, mixer (+4 more)

### Community 97 - "Community 97"
Cohesion: 0.12
Nodes (26): UInt64, AlignOffsetAlloc_Alloc(), AlignOffsetAlloc_CreateVTable(), AlignOffsetAlloc_Free(), BigAlloc(), BigFree(), ConvertUInt64ToHex(), ConvertUInt64ToString() (+18 more)

### Community 98 - "Community 98"
Cohesion: 0.11
Nodes (10): PacketStream::PacketStream(), Packet, buffer, message, PacketStream, packets, ParseMessages(), CompatRead() (+2 more)

### Community 99 - "Community 99"
Cohesion: 0.09
Nodes (10): CGUICustomCheckBox, Background, Border, CGUICustomCheckBox::CGUICustomCheckBox(), Checked, checkTime, override_color, Pressed (+2 more)

### Community 100 - "Community 100"
Cohesion: 0.07
Nodes (18): CGUICustomContextMenu, AllowFocus, ChangeTime, CloseHandling, EventParent, HighLighted, Items, LastFont (+10 more)

### Community 101 - "Community 101"
Cohesion: 0.07
Nodes (16): CGUICustomTabControl, ActiveTab, Border, CurrentScrollTabIndex, DownButton, FillBackground, ScrollControl, TabExtraWidth (+8 more)

### Community 102 - "Community 102"
Cohesion: 0.07
Nodes (25): DiscordWrapper, connected, DiscordSecret, game_id, host, pass, initialized, presence (+17 more)

### Community 103 - "Community 103"
Cohesion: 0.12
Nodes (30): ma_biquad_float_to_fp(), ma_lpf, ma_lpf1, ma_lpf1_config, ma_lpf1_get_heap_layout(), ma_lpf1_get_heap_size(), ma_lpf1_get_latency(), ma_lpf1_init() (+22 more)

### Community 104 - "Community 104"
Cohesion: 0.09
Nodes (11): CGUICustomText::getActiveColor(), CGUICustomText::getBackgroundColor(), CGUICustomText::getOverrideColor(), CGUIProgressBar, AutomaticTextFormat, bindColorsToSkin, CGUIProgressBar::CGUIProgressBar(), EmptyColor (+3 more)

### Community 105 - "Community 105"
Cohesion: 0.08
Nodes (17): CGUITTAssistDelete, CGUITTGlyphPage, available_slots, dirty, driver, glyph_to_be_paged, name, preloaded_pixel_mode (+9 more)

### Community 106 - "Community 106"
Cohesion: 0.09
Nodes (15): IProgressBar::draw(), IGUIStaticText, IProgressBar, bar, border, bordercolor, empty, emptycolor (+7 more)

### Community 107 - "Community 107"
Cohesion: 0.09
Nodes (18): ma_create_and_configure_AAudioStreamBuilder__aaudio(), ma_device_init_by_type__aaudio(), ma_device_start__aaudio(), ma_device_start_stream__aaudio(), ma_device_stop__aaudio(), ma_device_stop_stream__aaudio(), ma_open_stream__aaudio(), ma_open_stream_and_close_builder__aaudio() (+10 more)

### Community 108 - "Community 108"
Cohesion: 0.15
Nodes (4): CGUICustomContextMenu::CGUICustomContextMenu(), CGUICustomContextMenu::addSeparator(), CGUICustomContextMenu::getItemCount(), CGUICustomContextMenu::getSelectedItem()

### Community 109 - "Community 109"
Cohesion: 0.07
Nodes (21): CLookToRead2, CSecToLook, CSecToRead, ESzSeek, IByteIn, IByteOut, ILookInStream, Int16 (+13 more)

### Community 110 - "Community 110"
Cohesion: 0.09
Nodes (13): Panel::doResizingStuff(), Panel::getSubpanel(), Panel::getSubPaneRect(), Panel::updateAbsolutePosition(), IGUIScrollBar, Panel, hasHorizontalScrolling, hasVerticalScrolling (+5 more)

### Community 111 - "Community 111"
Cohesion: 0.09
Nodes (28): ma_calculate_frame_count_after_resampling(), ma_data_source_get_cursor_in_pcm_frames(), ma_data_source_get_cursor_in_seconds(), ma_data_source_get_data_format(), ma_data_source_get_length_in_pcm_frames(), ma_data_source_get_length_in_seconds(), ma_data_source_is_looping(), ma_data_source_node_init() (+20 more)

### Community 112 - "Community 112"
Cohesion: 0.15
Nodes (12): CGUICustomTabControl::getTabIndex(), CGUICustomTabControl::calcTabPos(), CGUICustomTabControl::draw(), CGUICustomTabControl::getActiveTab(), CGUICustomTabControl::getTabCount(), CGUICustomTabControl::getTabExtraWidth(), CGUICustomTabControl::getTabHeight(), CGUICustomTabControl::getTabMaxWidth() (+4 more)

### Community 113 - "Community 113"
Cohesion: 0.14
Nodes (3): CGUITTFont::getKerningHeight(), uchar32_t, ustring

### Community 114 - "Community 114"
Cohesion: 0.10
Nodes (11): CGUIWindowedTabControl, CGUIWindowedTabControl::~CGUIWindowedTabControl(), clientRect, tabControl, tabHeight, window, windowBorders, getTabControlHeight() (+3 more)

### Community 115 - "Community 115"
Cohesion: 0.15
Nodes (9): ImageManager::ClearCachedTextures(), ImageManager::Initial(), ImageManager::RefreshCachedTextures(), ImageManager::RefreshCovers(), hasNPotSupport(), imageCleanTransparent(), imageScaleNNAAUnthreaded(), npot2() (+1 more)

### Community 116 - "Community 116"
Cohesion: 0.09
Nodes (19): Args, Callable, GetLdrModule(), GetModuleHandleFromPtr(), IncLoadCount(), LDR_MODULE, LoaderLock(), make_overridden_functions_array() (+11 more)

### Community 117 - "Community 117"
Cohesion: 0.07
Nodes (28): IGUIImage, IGUITab, IGUITabControl, info_panel_elements, btnClearChat, btnClearLog, btnExpandChat, btnExpandLog (+20 more)

### Community 118 - "Community 118"
Cohesion: 0.18
Nodes (28): ma_job, data, order, ma_job_process__noop(), ma_job_process__quit(), ma_job_process__resource_manager__free_data_stream(), ma_job_process__resource_manager__load_data_stream(), ma_job_process__resource_manager__page_data_stream() (+20 more)

### Community 119 - "Community 119"
Cohesion: 0.13
Nodes (8): SoundSFMLBase, SoundBackendHelper<SoundSFMLBase>::make_ptr(), buffers, cur_music, music, music_volume, sound_volume, sounds

### Community 120 - "Community 120"
Cohesion: 0.08
Nodes (26): main_menu_panel_elements, btnCommitLogExit, btnDeckEdit, btnLanMode, btnModeExit, btnOnlineMode, btnReplayMode, btnSingleMode (+18 more)

### Community 121 - "Community 121"
Cohesion: 0.12
Nodes (10): SoundIrrklang, SoundIrrklang, SoundBackendHelper<SoundIrrklang>::make_ptr(), bgmVolume, loader, sfxVolume, soundBGM, soundEngine (+2 more)

### Community 122 - "Community 122"
Cohesion: 0.18
Nodes (25): ma_async_notification_poll__on_signal(), ma_async_notification_signal(), ma_decoder_get_cursor_in_pcm_frames(), ma_fence_release(), ma_job_process__resource_manager__free_data_buffer(), ma_job_process__resource_manager__free_data_buffer_node(), ma_job_process__resource_manager__load_data_buffer(), ma_job_process__resource_manager__page_data_buffer_node() (+17 more)

### Community 123 - "Community 123"
Cohesion: 0.13
Nodes (20): ma_encoder, config, data, ma_encoder_init(), ma_encoder_init_file(), ma_encoder_init_file_w(), ma_encoder_init__internal(), ma_encoder_init_vfs() (+12 more)

### Community 124 - "Community 124"
Cohesion: 0.12
Nodes (24): ma_resource_manager_data_buffer_init(), ma_resource_manager_data_buffer_init_copy(), ma_resource_manager_data_buffer_init_ex(), ma_resource_manager_data_buffer_init_w(), ma_resource_manager_data_source, ma_resource_manager_data_source_get_available_frames(), ma_resource_manager_data_source_get_length_in_pcm_frames(), ma_resource_manager_data_source_init() (+16 more)

### Community 125 - "Community 125"
Cohesion: 0.12
Nodes (15): fileCheckReservedLock(), fileFileSize(), fileRead(), IReadFile, irrdb_open(), irrfile_t, base, file (+7 more)

### Community 126 - "Community 126"
Cohesion: 0.12
Nodes (5): SoundBackend, SoundBackendHelper<SoundMixer3Base>::make_ptr(), SoundBackendHelper<SoundMixerBase>::make_ptr(), SoundBackendHelper<SoundThreadedBackendHelper<T>>, SoundThreadedBackend::SoundThreadedBackend()

### Community 127 - "Community 127"
Cohesion: 0.14
Nodes (24): ma_decoder_internal_on_seek__custom(), ma_decoder__on_seek_memory(), ma_decoder__on_seek_vfs(), ma_decoder__on_tell_vfs(), ma_decoder_seek_bytes(), ma_default_vfs_seek(), ma_default_vfs_seek__stdio(), ma_default_vfs_seek__win32() (+16 more)

### Community 128 - "Community 128"
Cohesion: 0.16
Nodes (20): ma_dr_mp3_copy_allocation_callbacks_or_defaults(), ma_dr_mp3_free(), ma_dr_mp3__free_default(), ma_dr_mp3__free_from_callbacks(), ma_dr_mp3__full_read_and_close_f32(), ma_dr_mp3__full_read_and_close_s16(), ma_dr_mp3_init(), ma_dr_mp3_init_file_with_metadata() (+12 more)

### Community 129 - "Community 129"
Cohesion: 0.15
Nodes (10): main(), parse_args(), resolve_cdbs(), load_cdb(), load_ygoprodeck(), merge_official(), main(), parse_args() (+2 more)

### Community 130 - "Community 130"
Cohesion: 0.18
Nodes (23): ISeqInStream, ISeqOutStream, ISzAllocPtr, AllocRefs(), LzInWindow_Create(), LzInWindow_Free(), MatchFinder_Create(), MatchFinder_Free() (+15 more)

### Community 131 - "Community 131"
Cohesion: 0.15
Nodes (6): CGUIFileSelectListBox::getVerticalScrollBar(), CGUIFileSelectListBox::draw(), CGUIFileSelectListBox::getItemCount(), CGUIFileSelectListBox::isAutoScrollEnabled(), CGUIFileSelectListBox::recalculateItemHeight(), CGUIFileSelectListBox::recalculateScrollPos()

### Community 132 - "Community 132"
Cohesion: 0.09
Nodes (23): HostInfo, best_of, draw_count, duel_flag_high, duel_flag_low, duel_rule, extra_rules, forbiddentypes (+15 more)

### Community 133 - "Community 133"
Cohesion: 0.10
Nodes (17): Card databases (BabelCdb/cdb), Lua card scripts / expansions, Custom Brazilian cards DB (zz_cartas_caseiras.cdb), Duel table design system, Duel field web prototype, EDOPro Client, Irrlicht Engine, install.sh (Linux installer) (+9 more)

### Community 134 - "Community 134"
Cohesion: 0.09
Nodes (22): IGUIComboBox, server_lobby_page_elements, btnCreateHost2, btnFilterRelayMode, btnJoinCancel2, btnJoinHost2, btnLanRefresh2, btnRPNo (+14 more)

### Community 135 - "Community 135"
Cohesion: 0.09
Nodes (22): STBVorbisError, VORBIS_bad_packet_type, VORBIS_cant_find_last_page, VORBIS_continued_packet_flag_invalid, VORBIS_feature_not_supported, VORBIS_file_open_failure, VORBIS_incorrect_stream_serial_number, VORBIS_invalid_api_mixing (+14 more)

### Community 136 - "Community 136"
Cohesion: 0.11
Nodes (9): IImage, SGUITTGlyph, advance, glyph_page, isLoaded, offset, parent, source_rect (+1 more)

### Community 137 - "Community 137"
Cohesion: 0.10
Nodes (18): ReplayStream, SingleMode, DuelOptions, drawCountPerTurn, duelFlags, handTestNoOpponent, scriptName, startingDrawCount (+10 more)

### Community 138 - "Community 138"
Cohesion: 0.21
Nodes (21): ma_channel_converter, ma_channel_converter_process_pcm_frames(), ma_channel_converter_process_pcm_frames__mono_in(), ma_channel_converter_process_pcm_frames__passthrough(), ma_channel_converter_process_pcm_frames__shuffle(), ma_convert_pcm_frames_format(), ma_data_converter, ma_data_converter_get_required_input_frame_count() (+13 more)

### Community 139 - "Community 139"
Cohesion: 0.13
Nodes (6): android_get_device_api_level(), COSAndroidOperator, COSAndroidOperator::COSAndroidOperator(), OperatingSystem, COSAndroidOperator::getOperatingSystemVersion(), COSAndroidOperator::getTextFromClipboard()

### Community 140 - "Community 140"
Cohesion: 0.10
Nodes (11): CardSetcodes(), check_set_code(), SEARCH_MODIFIER, SEARCH_MODIFIER_ARCHETYPE_ONLY, SEARCH_MODIFIER_NAME_ONLY, SEARCH_MODIFIER_NEGATIVE_LOOKUP, SEARCH_MODIFIER_TEXT_ONLY, SearchParameter (+3 more)

### Community 141 - "Community 141"
Cohesion: 0.18
Nodes (7): IGUIFont, IGUIScrollBar, CGUICustomMenu, CGUICustomMenu::CGUICustomMenu(), CGUICustomMenu::draw(), CGUICustomMenu::recalculateSize(), CGUICustomMenu::updateAbsolutePosition()

### Community 142 - "Community 142"
Cohesion: 0.10
Nodes (6): CGUITab, BackColor, DrawBackground, Number, OverrideTextColorEnabled, TextColor

### Community 143 - "Community 143"
Cohesion: 0.19
Nodes (16): add_entry(), bit_reverse(), codebook_decode_scalar(), codebook_decode_scalar_raw(), compute_accelerated_huffman(), compute_codewords(), compute_sorted_huffman(), crc32_update() (+8 more)

### Community 144 - "Community 144"
Cohesion: 0.19
Nodes (13): build_report(), card_names(), card_priority(), csv_row(), entry_from_match(), load_official(), main(), make_entry() (+5 more)

### Community 145 - "Community 145"
Cohesion: 0.11
Nodes (12): Cell, BrokenText, Color, Data, IsOverrideColor, Text, Column, Name (+4 more)

### Community 146 - "Community 146"
Cohesion: 0.14
Nodes (7): CGUICustomTable::getItemHeight(), CGUICustomTable::getActiveColumn(), CGUICustomTable::getActiveColumnOrdering(), CGUICustomTable::getColumnCount(), CGUICustomTable::getDrawFlags(), CGUICustomTable::getRowCount(), CGUICustomTable::getSelected()

### Community 148 - "Community 148"
Cohesion: 0.11
Nodes (16): ProgressBarStatus, newFile, progressBottom, progressText, progressTop, subProgressText, RepoGui, commit_history_full (+8 more)

### Community 149 - "Community 149"
Cohesion: 0.11
Nodes (18): SettingsPane, chkAlternativePhaseLayout, chkAutoChainOrder, chkEnableMusic, chkEnableSound, chkHideChainButtons, chkIgnoreDeckContents, chkIgnoreOpponents (+10 more)

### Community 150 - "Community 150"
Cohesion: 0.13
Nodes (9): IsUnderKernelex(), Args, Callable, function_cast(), GetRealOSVersion(), if_nametoindex(), internalimpGetVersionExW(), internalimplif_nametoindex() (+1 more)

### Community 151 - "Community 151"
Cohesion: 0.17
Nodes (12): ma_allocate_AudioBufferList__coreaudio(), ma_config_to_WAVEFORMATEXTENSIBLE(), ma_deinterleave_pcm_frames(), ma_device__jack_buffer_size_callback(), ma_device__jack_process_callback(), ma_device_realloc_AudioBufferList__coreaudio(), ma_encoder__on_init_wav(), ma_get_bytes_per_sample() (+4 more)

### Community 152 - "Community 152"
Cohesion: 0.11
Nodes (18): limitation_search_filters, LIMITATION_FILTER_ALL, LIMITATION_FILTER_ANIME, LIMITATION_FILTER_BANNED, LIMITATION_FILTER_CUSTOM, LIMITATION_FILTER_ILLEGAL, LIMITATION_FILTER_LEGEND, LIMITATION_FILTER_LIMITED (+10 more)

### Community 153 - "Community 153"
Cohesion: 0.14
Nodes (7): Game::WaitFrameSignal(), LockIf(), Signal, mut, _nowait, val, mutex

### Community 154 - "Community 154"
Cohesion: 0.11
Nodes (11): RepoManager, all_repos, all_repos_count, available_repos, cloning_threads, cv, fetchReturnValue, read_only (+3 more)

### Community 155 - "Community 155"
Cohesion: 0.17
Nodes (16): ma_async_notification_poll_init(), ma_async_notification_poll_is_signalled(), ma_job_init(), ma_job_process(), ma_resource_manager_data_buffer_next_execution_order(), ma_resource_manager_data_buffer_node_acquire_critical_section(), ma_resource_manager_data_buffer_node_increment_ref(), ma_resource_manager_data_buffer_uninit() (+8 more)

### Community 156 - "Community 156"
Cohesion: 0.20
Nodes (6): main(), read_jsonl(), main(), parse_args(), read_json(), read_jsonl()

### Community 157 - "Community 157"
Cohesion: 0.14
Nodes (9): IosExposedVideoData, device_type, exposed_data, SEvent, SExposedVideoData, TextInputDelegate, -alertViewclickedButtonAtIndex, UiPickerViewDelegate (+1 more)

### Community 158 - "Community 158"
Cohesion: 0.12
Nodes (12): SItem, AutoChecking, Checked, CommandId, Dim, Element, Enabled, IsCustom (+4 more)

### Community 159 - "Community 159"
Cohesion: 0.12
Nodes (17): GitRepo, core_path, data_path, has_core, history, internal_ready, is_language, language (+9 more)

### Community 160 - "Community 160"
Cohesion: 0.16
Nodes (6): CreateBinaryData(), CreateHeader(), GetFilename(), main(), ReadBinaryFile(), WriteTableToFile()

### Community 161 - "Community 161"
Cohesion: 0.24
Nodes (10): build_index(), clean_forms(), decoded_name(), find_code(), is_extra_dir(), is_token_dir(), main(), write_deck() (+2 more)

### Community 162 - "Community 162"
Cohesion: 0.23
Nodes (9): add_setcode(), build_cdb(), build_script_index(), image_path(), image_score(), main(), needs_script(), numeric() (+1 more)

### Community 163 - "Community 163"
Cohesion: 0.18
Nodes (12): ma_context_enumerate_devices_sink_callback__pulse(), ma_context_enumerate_devices_source_callback__pulse(), ma_context_get_device_info_sink_callback__pulse(), ma_context_get_device_info_source_callback__pulse(), ma_context_get_sink_info__pulse(), ma_device__pa_buffer_attr_new(), ma_device_sink_info_callback(), ma_device_sink_name_callback() (+4 more)

### Community 164 - "Community 164"
Cohesion: 0.12
Nodes (13): CLIENT_ID, _TEB_2K, ActiveRpcInfo, Cid, EnvironmentPointer, FreeStackOnTermination, HasFiberData, IdealProcessor (+5 more)

### Community 165 - "Community 165"
Cohesion: 0.12
Nodes (14): _LDR_MODULE, BaseAddress, BaseDllName, EntryPoint, Flags, FullDllName, HashTableEntry, InInitializationOrderModuleList (+6 more)

### Community 166 - "Community 166"
Cohesion: 0.12
Nodes (15): _PEB_2K, BeingDebugged, ImageBaseAddress, InheritedAddressSpace, LoaderData, LoaderLock, Mutant, ProcessHeap (+7 more)

### Community 167 - "Community 167"
Cohesion: 0.27
Nodes (7): card_sorter(), check_both_skills(), check_codes(), check_either_skills(), check_skills(), get_monster_card_type(), is_skill()

### Community 168 - "Community 168"
Cohesion: 0.13
Nodes (15): DERR_TYPE, CARDCOUNT, EXTRACOUNT, FORBTYPE, INVALIDSIZE, LFLIST, MAINCOUNT, NONE (+7 more)

### Community 170 - "Community 170"
Cohesion: 0.14
Nodes (14): CGUIWindowedTabControl, IGUIButton, IGUICheckBox, IGUIComboBox, IGUIEditBox, IGUIEnvironment, IGUIScrollBar, IGUIStaticText (+6 more)

### Community 171 - "Community 171"
Cohesion: 0.13
Nodes (15): ma_sio_par, appbufsz, bits, bps, bufsz, le, __magic, msb (+7 more)

### Community 172 - "Community 172"
Cohesion: 0.24
Nodes (12): build_index(), is_fusion(), is_ritual_monster(), is_ritual_spell(), lua_script(), main(), line(), section() (+4 more)

### Community 173 - "Community 173"
Cohesion: 0.16
Nodes (11): Check(), DtorType, DtorType_t, GetFirstArg, GetFirstArg<Ret(*)(Arg1, Args...)>, GetReturnObject_t, Identity, MakeUnique() (+3 more)

### Community 174 - "Community 174"
Cohesion: 0.18
Nodes (5): KlangLoader::createIrrKlangDevice(), ISoundEngine, KlangLoader, createdevice, library

### Community 175 - "Community 175"
Cohesion: 0.18
Nodes (4): CGUICustomTable::CGUICustomTable(), CGUICustomTable::getActiveFont(), CGUICustomTable::getOverrideFont(), CGUICustomTable::setOverrideFont()

### Community 176 - "Community 176"
Cohesion: 0.14
Nodes (9): ListItem, icon, isDirectory, ListItemOverrideColor, Color, Use, OverrideColors, reltext (+1 more)

### Community 177 - "Community 177"
Cohesion: 0.14
Nodes (12): FadingUnit, autoFadeoutFrame, fadingDest, fadingFrame, fadingLR, fadingSize, fadingUL, guiFading (+4 more)

### Community 178 - "Community 178"
Cohesion: 0.19
Nodes (10): load_parameter, code, index, timestamp, type, imgType, ART, COVER (+2 more)

### Community 179 - "Community 179"
Cohesion: 0.14
Nodes (13): _CLIENT_ID, UniqueProcess, UniqueThread, _RTL_USER_PROCESS_PARAMETERS_2K, ConsoleFlags, ConsoleHandle, DebugFlags, Flags (+5 more)

### Community 181 - "Community 181"
Cohesion: 0.15
Nodes (13): CardData, alias, attack, attribute, code, defense, level, link_marker (+5 more)

### Community 182 - "Community 182"
Cohesion: 0.15
Nodes (13): IGUIEditBox, IGUIListBox, lan_panel_elements, btnCreateHost, btnJoinCancel, btnJoinHost, btnLanRefresh, ebJoinHost (+5 more)

### Community 183 - "Community 183"
Cohesion: 0.15
Nodes (9): ActionCallbackDelegate, -textFieldDidEndEditing, UiPickerDelegate, -getSelected, -numberOfComponentsInPickerView, -pickerViewdidSelectRowinComponent, -pickerViewnumberOfRowsInComponent, -pickerViewtitleForRowforComponent (+1 more)

### Community 184 - "Community 184"
Cohesion: 0.21
Nodes (3): Xoshiro256StarStar, s, generator

### Community 185 - "Community 185"
Cohesion: 0.26
Nodes (6): main(), make_plan(), unique_name(), update_json(), update_text(), repair()

### Community 187 - "Community 187"
Cohesion: 0.18
Nodes (11): ClientVersion, client, core, CTOS_JoinGame, gameid, pass, version, version2 (+3 more)

### Community 188 - "Community 188"
Cohesion: 0.33
Nodes (11): setup_free(), alloc, stb_vorbis_open_file(), stb_vorbis_open_file_section(), stb_vorbis_open_filename(), stb_vorbis_open_memory(), stb_vorbis_open_pushdata(), vorbis_alloc() (+3 more)

### Community 189 - "Community 189"
Cohesion: 0.17
Nodes (12): ActionType, LOOP_MUSIC, MUSIC_PLAYING, PAUSE_MUSIC, PLAY_MUSIC, PLAY_SOUND, SET_MUSIC_VOLUME, SET_SOUND_VOLUME (+4 more)

### Community 190 - "Community 190"
Cohesion: 0.18
Nodes (11): LAUNCH_PARAM, CHANGELOG, COUNT, DISCORD, MUTE, ONLY_CLONE_REPOS, OVERRIDE_UPDATE_URL, REPOS_READ_ONLY (+3 more)

### Community 192 - "Community 192"
Cohesion: 0.18
Nodes (3): COSiOSOperator, ClipboardString, OperatingSystem

### Community 193 - "Community 193"
Cohesion: 0.18
Nodes (7): ListItem, Icon, ListItemOverrideColor, Color, Use, OverrideColors, Text

### Community 194 - "Community 194"
Cohesion: 0.18
Nodes (11): STOC_Chat2, client_name, is_team, msg, PLAYER_TYPE, PTYPE_DUELIST, PTYPE_OBS, PTYPE_SYSTEM (+3 more)

### Community 195 - "Community 195"
Cohesion: 0.25
Nodes (9): ma_audio_buffer_ref_init(), ma_data_source_config, ma_data_source_init(), ma_noise_get_heap_layout(), ma_noise_get_heap_size(), ma_noise_init(), ma_noise_init_preallocated(), ma_paged_audio_buffer_config (+1 more)

### Community 196 - "Community 196"
Cohesion: 0.40
Nodes (10): get_seek_page_info(), getn(), go_to_page_before(), seek_to_sample_coarse(), set_file_offset(), stb_vorbis_get_file_offset(), stb_vorbis_seek_start(), stb_vorbis_stream_length_in_samples() (+2 more)

### Community 197 - "Community 197"
Cohesion: 0.20
Nodes (7): _PEB_LDR_DATA_2K, InInitializationOrderModuleList, Initialized, InLoadOrderModuleList, InMemoryOrderModuleList, Length, SsHandle

### Community 198 - "Community 198"
Cohesion: 0.20
Nodes (9): tagWAVEHDR, dwBufferLength, dwBytesRecorded, dwFlags, dwLoops, dwUser, lpData, lpNext (+1 more)

### Community 200 - "Community 200"
Cohesion: 0.20
Nodes (10): CTEXT_SCROLLING_TYPE, BOTTOM_TO_TOP, BOTTOM_TO_TOP_BOUNCING, LEFT_TO_RIGHT, LEFT_TO_RIGHT_BOUNCING, NO_SCROLLING, RIGHT_TO_LEFT, RIGHT_TO_LEFT_BOUNCING (+2 more)

### Community 202 - "Community 202"
Cohesion: 0.22
Nodes (6): duelist, deck_error, odeck, pdeck, player, ready

### Community 203 - "Community 203"
Cohesion: 0.36
Nodes (4): CheckHand(), ClientField::GetHoverField(), MouseToField(), MouseToPlane()

### Community 204 - "Community 204"
Cohesion: 0.20
Nodes (10): IImage, load_return, code, path, status, texture, loadStatus, LOAD_FAIL (+2 more)

### Community 206 - "Community 206"
Cohesion: 0.20
Nodes (10): Action, arg, type, Argument, is_playing, loop, pause, play_music (+2 more)

### Community 207 - "Community 207"
Cohesion: 0.22
Nodes (4): has_mojibake(), is_mojibake_char(), official_index(), strip_copy_suffix()

### Community 208 - "Community 208"
Cohesion: 0.25
Nodes (5): ma_audio_worklet_process_callback__webaudio(), ma_audio_worklet_processor_created__webaudio(), ma_audio_worklet_thread_initialized__webaudio(), ma_logd(), log

### Community 209 - "Community 209"
Cohesion: 0.22
Nodes (3): CGUIFileSelectListBox::clear(), CGUIFileSelectListBox::LoadFolderContents(), CGUIFileSelectListBox::updateAbsolutePosition()

### Community 210 - "Community 210"
Cohesion: 0.22
Nodes (9): preloadStatus, LOADED, LOADING, NONE, WAIT_DOWNLOAD, texture_map_entry, preload_status, texture (+1 more)

### Community 211 - "Community 211"
Cohesion: 0.25
Nodes (4): MenuHandler, prev_operation, prev_sel, synchronized_elements

### Community 212 - "Community 212"
Cohesion: 0.22
Nodes (9): operator==(), DeckSizes, extra, main, side, Sizes, max, min (+1 more)

### Community 213 - "Community 213"
Cohesion: 0.22
Nodes (9): ERROR_TYPE, DECKERROR, JOINERROR, SIDEERROR, VERERROR, VERERROR2, STOC_ErrorMsg, code (+1 more)

### Community 214 - "Community 214"
Cohesion: 0.22
Nodes (7): CommitHistory, error, full_history, partial_history, warning, GitCbPayload, rm

### Community 216 - "Community 216"
Cohesion: 0.32
Nodes (4): addTab(), insertTab(), IGUIButton, IGUISkin

### Community 219 - "Community 219"
Cohesion: 0.25
Nodes (5): ButtonSprite, Color, Index, Loop, Scale

### Community 220 - "Community 220"
Cohesion: 0.29
Nodes (7): JoinError, error, etype, JERR_TYPE, JERR_PASSWORD, JERR_REFUSED, JERR_UNABLE

### Community 221 - "Community 221"
Cohesion: 0.25
Nodes (8): ReplayHeader, datasize, flag, hash, id, props, timestamp, version

### Community 223 - "Community 223"
Cohesion: 0.25
Nodes (8): ma_sio_cap, confs, enc, nconf, __pad, pchan, rate, rchan

### Community 224 - "Community 224"
Cohesion: 0.46
Nodes (7): bundle_if_exists(), bundle_if_exists_ios(), compress_if_exist(), copy_compressed_if_exists(), copy_if_exists(), predeploy.sh script, strip_if_exists()

### Community 225 - "Community 225"
Cohesion: 0.46
Nodes (7): bundle_if_exists(), bundle_if_exists_ios(), compress_if_exist(), copy_compressed_if_exists(), copy_if_exists(), predeploy_meson.sh script, strip_if_exists()

### Community 227 - "Community 227"
Cohesion: 0.29
Nodes (7): SORT_MODIFIER, SORT_MODIFIER_ATK_DESC, SORT_MODIFIER_DEF_DESC, SORT_MODIFIER_LEVEL_DESC, SORT_MODIFIER_NAME_ASC, SORT_MODIFIER_PASSCODE_ASC, SORT_MODIFIER_PASSCODE_DESC

### Community 229 - "Community 229"
Cohesion: 0.29
Nodes (7): HostPacket, host, identifier, ipaddr, name, port, version

### Community 230 - "Community 230"
Cohesion: 0.29
Nodes (7): unzip_payload, cur, filename, is_new, payload, percentage, tot

### Community 231 - "Community 231"
Cohesion: 0.40
Nodes (3): SComboData, Data, Name

### Community 232 - "Community 232"
Cohesion: 0.33
Nodes (6): CARD_TYPE_FILTER, CARD_TYPE_FILTER_ALL, CARD_TYPE_FILTER_MONSTER, CARD_TYPE_FILTER_SKILL, CARD_TYPE_FILTER_SPELL, CARD_TYPE_FILTER_TRAP

### Community 233 - "Community 233"
Cohesion: 0.33
Nodes (5): DeckError, code, count, etype, type

### Community 234 - "Community 234"
Cohesion: 0.33
Nodes (4): compute_bitreverse(), ilog(), inverse_mdct_naive(), neighbors()

### Community 236 - "Community 236"
Cohesion: 0.50
Nodes (3): deploy_multirole_ubuntu.sh script, setup_multirole_ubuntu.sh script, stage_repo()

### Community 238 - "Community 238"
Cohesion: 0.40
Nodes (5): CTOS_CreateGame, info, name, notes, pass

### Community 240 - "Community 240"
Cohesion: 0.50
Nodes (5): ma_data_source_set_looping(), ma_resource_manager_data_buffer_cb__set_looping(), ma_resource_manager_data_buffer_set_looping(), ma_resource_manager_data_source_set_looping(), ma_resource_manager_data_stream_set_looping()

### Community 241 - "Community 241"
Cohesion: 0.40
Nodes (5): ma_sio_conf, enc, pchan, rate, rchan

### Community 243 - "Community 243"
Cohesion: 0.40
Nodes (5): qsortfunc, SortCallback(), Sorter, m_callback, m_ptr

### Community 246 - "Community 246"
Cohesion: 0.50
Nodes (4): CoreLogOutput, CORE_LOG_NONE, CORE_LOG_TO_CHAT, CORE_LOG_TO_FILE

### Community 247 - "Community 247"
Cohesion: 0.50
Nodes (3): EdoproHandler, -spawn, -toggle

### Community 250 - "Community 250"
Cohesion: 0.50
Nodes (3): PKG_CONFIG, PKG_CONFIG_PATH, build_meson.sh script

### Community 252 - "Community 252"
Cohesion: 0.67
Nodes (3): ma_pthread_cond_t, __alignment, __data

### Community 253 - "Community 253"
Cohesion: 0.67
Nodes (3): ma_pthread_mutex_t, __alignment, __data

## Knowledge Gaps
- **2558 isolated node(s):** `OperatingSystem`, `default_attach_args`, `env`, `checkTime`, `Pressed` (+2553 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 3883 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **50 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `wchar_t` connect `Community 56` to `Community 128`, `Community 1`, `Community 131`, `Community 3`, `Community 4`, `Community 8`, `Community 9`, `Community 139`, `Community 14`, `Community 19`, `Community 22`, `Community 23`, `Community 24`, `Community 27`, `Community 155`, `Community 32`, `Community 37`, `Community 39`, `Community 40`, `Community 44`, `Community 48`, `Community 180`, `Community 52`, `Community 59`, `Community 62`, `Community 64`, `Community 72`, `Community 201`, `Community 73`, `Community 205`, `Community 79`, `Community 83`, `Community 89`, `Community 94`, `Community 226`, `Community 99`, `Community 231`, `Community 104`, `Community 108`, `Community 112`, `Community 113`, `Community 114`, `Community 116`, `Community 123`, `Community 124`?**
  _High betweenness centrality (0.152) - this node is a cross-community bridge._
- **What connects `OperatingSystem`, `default_attach_args`, `env` to the rest of the system?**
  _2558 weakly-connected nodes found - possible missing edges._
- **Should `Community 0` be split into smaller, more focused modules?**
  _Cohesion score 0.007462686567164179 - nodes in this community are weakly interconnected._
- **Why does `SColor` connect `Community 104` to `Community 131`, `Community 11`, `Community 142`, `Community 145`, `Community 19`, `Community 23`, `Community 26`, `Community 38`, `Community 40`, `Community 47`, `Community 176`, `Community 55`, `Community 56`, `Community 62`, `Community 193`, `Community 87`, `Community 219`, `Community 94`, `Community 99`, `Community 106`, `Community 113`, `Community 115`, `Community 245`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **Should `Community 1` be split into smaller, more focused modules?**
  _Cohesion score 0.015009161436201318 - nodes in this community are weakly interconnected._
- **Why does `Game` connect `Community 12` to `Community 134`, `Community 7`, `Community 8`, `Community 11`, `Community 19`, `Community 148`, `Community 153`, `Community 29`, `Community 30`, `Community 32`, `Community 41`, `Community 42`, `Community 47`, `Community 177`, `Community 182`, `Community 58`, `Community 60`, `Community 65`, `Community 211`, `Community 84`, `Community 88`, `Community 102`, `Community 106`, `Community 245`, `Community 117`, `Community 120`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._
- **Should `Community 2` be split into smaller, more focused modules?**
  _Cohesion score 0.024489795918367346 - nodes in this community are weakly interconnected._