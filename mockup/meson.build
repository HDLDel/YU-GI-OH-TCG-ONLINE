mockup_inc = include_directories('../gframe')

# Prévia visual nativa do novo tema. Não faz parte do executável do jogo.
edopro_mockup = executable(
	'edopro-mockup',
	[
		'main.cpp',
		'../gframe/CGUITTFont/CGUITTFont.cpp',
	],
	include_directories : mockup_inc,
	dependencies : [
		irrlicht_dep,
		freetype2_dep,
		fmt_dep,
	],
	install : false,
)
