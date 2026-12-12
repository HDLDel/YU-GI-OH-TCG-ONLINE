// -----------------------------------------------------------------------------
// EDOPro - Previa visual do novo tema (mockup nativo em Irrlicht)
//
// IMPORTANTE: este mockup NAO reorganiza nada. Ele reproduz as MESMAS posicoes
// e o MESMO fluxo do menu principal real do EDOPro (gframe/game.cpp):
//
//   - Resolucao-base do jogo: 1024 x 640 (ver env->getRootGUIElement()).
//   - Janela do menu: x = 510 +/- mainMenuWidth/2, y = 200..450.
//   - mainMenuWidth = max(280, largura do titulo de versao + 15).
//   - Botoes: 260 x 30 na base, espacamento vertical de 35, comecando em y=30.
//   - Barra de menu superior e botao de configuracoes no canto inferior esquerdo.
//
// So a PELE muda: cores, tipografia, cantos, sombras e estados de hover.
// A unica textura externa e o fundo (textures/bg_menu.png), localizado a partir
// do executavel, entao funciona mesmo abrindo de dentro de build/mockup.
// -----------------------------------------------------------------------------

#include <irrlicht.h>
#include "CGUITTFont/CGUITTFont.h"

#include <algorithm>
#include <cmath>
#include <cstdio>
#include <string>
#include <vector>

#ifdef _WIN32
#include <windows.h>
#else
#include <limits.h>
#include <unistd.h>
#endif

using namespace irr;
using namespace core;
using namespace video;
using namespace gui;
using namespace scene;

namespace {

constexpr f32 PI_F = 3.14159265358979323846f;

// Fatores fixos do mockup: mesma convencao do jogo (janela = 1024x640 * dpi).
constexpr f32 DPI = 1.25f;
constexpr s32 WIN_W = (s32)(1024 * DPI); // 1280
constexpr s32 WIN_H = (s32)(640 * DPI);  // 800

// -----------------------------------------------------------------------------
// Cores (MODERNAS) - direcao DESIGN.md: navy mineral, grafite, dourado discreto,
// ciano para destaque e rubi para acoes de saida.
// -----------------------------------------------------------------------------
SColor rgb(u32 r, u32 g, u32 b, u32 a = 255) { return SColor(a, r, g, b); }
SColor withAlpha(SColor c, u32 a) { return SColor(a, c.getRed(), c.getGreen(), c.getBlue()); }
SColor mix(SColor a, SColor b, f32 t) {
	t = std::clamp(t, 0.0f, 1.0f);
	auto m = [t](u32 x, u32 y) { return (u32)std::lround((f32)x + ((f32)y - (f32)x) * t); };
	return SColor(m(a.getAlpha(), b.getAlpha()), m(a.getRed(), b.getRed()),
		m(a.getGreen(), b.getGreen()), m(a.getBlue(), b.getBlue()));
}

const SColor COL_TEXT       = rgb(214, 224, 240);
const SColor COL_GOLD       = rgb(226, 186, 108);
const SColor COL_CYAN       = rgb(56, 225, 255);
const SColor COL_RUBY       = rgb(255, 92, 122);

const SColor COL_PANEL_TOP    = rgb(15, 22, 40);
const SColor COL_PANEL_BOTTOM = rgb(9, 14, 27);
const SColor COL_PANEL_BORDER = rgb(40, 53, 82);
const SColor COL_BTN_TOP      = rgb(24, 34, 58);
const SColor COL_BTN_HOVER    = rgb(34, 50, 84);
const SColor COL_BTN_BORDER   = rgb(46, 62, 96);

// -----------------------------------------------------------------------------
// Localizacao de assets
//
// A previa pode ser aberta de qualquer diretorio (por exemplo, de dentro de
// build/mockup). Por isso os assets sao procurados a partir do executavel e
// dos diretorios pais, e nao apenas do diretorio atual.
// -----------------------------------------------------------------------------
io::path executableDirectory() {
#ifdef _WIN32
	char buffer[MAX_PATH] = {};
	if(GetModuleFileNameA(nullptr, buffer, MAX_PATH) > 0) {
		io::path exe(buffer);
		const auto slash = exe.findLast('/');
		if(slash != -1)
			return exe.subString(0, slash);
	}
#else
	char buffer[PATH_MAX] = {};
	const auto len = readlink("/proc/self/exe", buffer, sizeof(buffer) - 1);
	if(len > 0) {
		buffer[len] = '\0';
		io::path exe(buffer);
		const auto slash = exe.findLast('/');
		if(slash > 0)
			return exe.subString(0, slash);
	}
#endif
	return io::path(".");
}

// Procura um caminho relativo no diretorio atual, no diretorio do executavel e
// nos seus pais (cobre build/mockup -> build -> raiz do projeto).
io::path findAsset(io::IFileSystem* fs, const io::path& relative) {
	std::vector<io::path> roots;
	roots.emplace_back(io::path("."));

	io::path dir = executableDirectory();
	for(int i = 0; i < 6 && !dir.empty(); ++i) {
		roots.push_back(dir);
		const auto slash = dir.findLast('/');
		if(slash <= 0)
			break;
		dir = dir.subString(0, slash);
	}

	for(const auto& root : roots) {
		io::path candidate = root;
		candidate += "/";
		candidate += relative;
		if(fs->existFile(candidate))
			return candidate;
	}
	return io::path();
}

// -----------------------------------------------------------------------------
// Canvas: primitivas 2D preenchidas (o draw2DPolygon do Irrlicht so faz contorno).
// -----------------------------------------------------------------------------
struct Canvas {
	IVideoDriver* d;

	void triangles(const std::vector<S3DVertex>& verts, const std::vector<u16>& idx) {
		if(verts.empty() || idx.size() < 3)
			return;
		SMaterial mat;
		mat.Lighting = false;
		mat.ZWriteEnable = EZW_OFF;
		mat.ZBuffer = ECFN_DISABLED;
		mat.MaterialType = EMT_TRANSPARENT_VERTEX_ALPHA;
		mat.BackfaceCulling = false;
		mat.FrontfaceCulling = false;
		d->setMaterial(mat);
		d->draw2DVertexPrimitiveList(verts.data(), (u32)verts.size(), idx.data(),
			(u32)(idx.size() / 3), EVT_STANDARD, EPT_TRIANGLES, EIT_16BIT);
	}

	void polygon(const std::vector<position2di>& pts, SColor color) {
		if(pts.size() < 3)
			return;
		std::vector<S3DVertex> verts;
		verts.reserve(pts.size());
		for(const auto& p : pts)
			verts.emplace_back((f32)p.X, (f32)p.Y, 0.0f, 0.0f, 0.0f, 1.0f, color, 0.0f, 0.0f);
		std::vector<u16> idx;
		idx.reserve((pts.size() - 2) * 3);
		for(u32 i = 1; i + 1 < pts.size(); ++i) {
			idx.push_back(0);
			idx.push_back((u16)i);
			idx.push_back((u16)(i + 1));
		}
		triangles(verts, idx);
	}

	void polygonGradient(const std::vector<position2di>& pts, SColor top, SColor bottom, s32 y0, s32 y1) {
		if(pts.size() < 3)
			return;
		const f32 h = (f32)std::max(1, y1 - y0);
		std::vector<S3DVertex> verts;
		verts.reserve(pts.size());
		for(const auto& p : pts) {
			const f32 t = std::clamp((f32)(p.Y - y0) / h, 0.0f, 1.0f);
			verts.emplace_back((f32)p.X, (f32)p.Y, 0.0f, 0.0f, 0.0f, 1.0f, mix(top, bottom, t), 0.0f, 0.0f);
		}
		std::vector<u16> idx;
		idx.reserve((pts.size() - 2) * 3);
		for(u32 i = 1; i + 1 < pts.size(); ++i) {
			idx.push_back(0);
			idx.push_back((u16)i);
			idx.push_back((u16)(i + 1));
		}
		triangles(verts, idx);
	}

	static std::vector<position2di> roundedPoints(const recti& r, s32 radius, s32 segments = 6) {
		std::vector<position2di> pts;
		const s32 w = r.getWidth();
		const s32 ht = r.getHeight();
		if(w <= 0 || ht <= 0)
			return pts;
		radius = std::clamp(radius, 0, std::min(w, ht) / 2);
		if(radius <= 0) {
			pts.emplace_back(r.UpperLeftCorner);
			pts.emplace_back(r.LowerRightCorner.X, r.UpperLeftCorner.Y);
			pts.emplace_back(r.LowerRightCorner);
			pts.emplace_back(r.UpperLeftCorner.X, r.LowerRightCorner.Y);
			return pts;
		}
		auto arc = [&](s32 cx, s32 cy, f32 a0, f32 a1) {
			for(s32 i = 0; i <= segments; ++i) {
				const f32 a = a0 + (a1 - a0) * (f32)i / (f32)segments;
				pts.emplace_back((s32)std::lround(cx + std::cos(a) * radius),
					(s32)std::lround(cy + std::sin(a) * radius));
			}
		};
		arc(r.UpperLeftCorner.X + radius, r.UpperLeftCorner.Y + radius, PI_F, PI_F * 1.5f);
		arc(r.LowerRightCorner.X - radius, r.UpperLeftCorner.Y + radius, PI_F * 1.5f, PI_F * 2.0f);
		arc(r.LowerRightCorner.X - radius, r.LowerRightCorner.Y - radius, 0.0f, PI_F * 0.5f);
		arc(r.UpperLeftCorner.X + radius, r.LowerRightCorner.Y - radius, PI_F * 0.5f, PI_F);

		std::vector<position2di> clean;
		clean.reserve(pts.size());
		for(const auto& p : pts) {
			if(clean.empty() || clean.back() != p)
				clean.push_back(p);
		}
		if(clean.size() > 1 && clean.front() == clean.back())
			clean.pop_back();
		return clean;
	}

	void rounded(const recti& r, s32 radius, SColor color) { polygon(roundedPoints(r, radius), color); }
	void roundedGradient(const recti& r, s32 radius, SColor top, SColor bottom) {
		polygonGradient(roundedPoints(r, radius), top, bottom, r.UpperLeftCorner.Y, r.LowerRightCorner.Y);
	}
	void roundedBorder(const recti& r, s32 radius, SColor fill, SColor border, s32 thickness = 1) {
		rounded(r, radius, border);
		recti inner = r;
		inner.UpperLeftCorner.X += thickness;
		inner.UpperLeftCorner.Y += thickness;
		inner.LowerRightCorner.X -= thickness;
		inner.LowerRightCorner.Y -= thickness;
		rounded(inner, std::max(0, radius - thickness), fill);
	}
	void circle(position2di c, s32 radius, SColor color) {
		if(radius <= 0)
			return;
		const s32 segs = std::clamp(radius * 3, 12, 48);
		std::vector<position2di> pts;
		pts.reserve(segs);
		for(s32 i = 0; i < segs; ++i) {
			const f32 a = 2.0f * PI_F * (f32)i / (f32)segs;
			pts.emplace_back(c.X + (s32)std::lround(std::cos(a) * radius),
				c.Y + (s32)std::lround(std::sin(a) * radius));
		}
		polygon(pts, color);
	}
	void rect(const recti& r, SColor color) { d->draw2DRectangle(color, r); }
	void gradientRect(const recti& r, SColor tl, SColor tr, SColor bl, SColor br) {
		d->draw2DRectangle(r, tl, tr, bl, br);
	}
	void line(position2di a, position2di b, SColor color) { d->draw2DLine(a, b, color); }

	// Quadrado girado (usado nas engrenagens).
	void rotatedSquare(position2di c, s32 half, f32 angle, SColor color) {
		std::vector<position2di> pts;
		for(int k = 0; k < 4; ++k) {
			const f32 a = angle + k * PI_F * 0.5f + PI_F * 0.25f;
			pts.emplace_back(c.X + (s32)std::lround(std::cos(a) * half * 1.4142f),
				c.Y + (s32)std::lround(std::sin(a) * half * 1.4142f));
		}
		polygon(pts, color);
	}
};

// -----------------------------------------------------------------------------
// Tipografia
// -----------------------------------------------------------------------------
struct Text {
	IGUIFont* font = nullptr;

	void draw(const wchar_t* text, const recti& r, SColor color, bool hcenter = false,
		bool vcenter = true, bool bold = false) const {
		if(!font || !text)
			return;
		core::stringw s(text);
		if(bold) {
			recti rr = r;
			font->draw(s, rr, color, hcenter, vcenter, &r);
			rr.UpperLeftCorner.X += 1;
			font->draw(s, rr, color, hcenter, vcenter, &r);
		} else {
			font->draw(s, r, color, hcenter, vcenter, &r);
		}
	}
	u32 width(const wchar_t* text) const {
		return (font && text) ? font->getDimension(text).Width : 0;
	}
	u32 height() const { return font ? font->getDimension(L"Ag").Height : 0; }
	void left(const wchar_t* text, s32 x, s32 y, s32 h, s32 maxW, SColor color, bool bold = false) const {
		draw(text, recti(x, y, x + maxW, y + h), color, false, true, bold);
	}
	void center(const wchar_t* text, const recti& r, SColor color, bool bold = false) const {
		draw(text, r, color, true, true, bold);
	}
	void right(const wchar_t* text, s32 xRight, s32 y, s32 h, SColor color, bool bold = false) const {
		draw(text, recti(xRight - (s32)width(text), y, xRight, y + h), color, false, true, bold);
	}
};

// -----------------------------------------------------------------------------
// Dados do menu real do EDOPro (rotulos em portugues, como em config/strings.conf)
// -----------------------------------------------------------------------------
enum MenuAction { MA_SERVERS, MA_LAN, MA_CHALLENGE, MA_REPLAYS, MA_DECKS, MA_EXIT };

struct MenuItem {
	const wchar_t* label;
	MenuAction action;
};

const MenuItem MENU_ITEMS[] = {
	{ L"Servidores", MA_SERVERS },
	{ L"Sala local", MA_LAN },
	{ L"Desafios", MA_CHALLENGE },
	{ L"Replays", MA_REPLAYS },
	{ L"Decks", MA_DECKS },
	{ L"Sair", MA_EXIT },
};
constexpr int MENU_COUNT = (int)(sizeof(MENU_ITEMS) / sizeof(MENU_ITEMS[0]));

const wchar_t* const TOP_ITEMS[] = { L"Repositórios", L"Sobre", L"Versão" };
constexpr int TOP_COUNT = 3;

// -----------------------------------------------------------------------------
// Aplicacao
// -----------------------------------------------------------------------------
class MockupApp : public IEventReceiver {
public:
	bool OnEvent(const SEvent& event) override {
		if(event.EventType == EET_MOUSE_INPUT_EVENT) {
			mouseX = event.MouseInput.X;
			mouseY = event.MouseInput.Y;
			if(event.MouseInput.Event == EMIE_LMOUSE_PRESSED_DOWN) {
				clicked = true;
				clickX = mouseX;
				clickY = mouseY;
			}
		} else if(event.EventType == EET_KEY_INPUT_EVENT && event.KeyInput.PressedDown) {
			if(event.KeyInput.Key == KEY_ESCAPE)
				escapePressed = true;
		}
		return false;
	}

	int run() {
		if(!create())
			return 1;
		lastFrame = device->getTimer()->getTime();
		while(device->run()) {
			const u32 now = device->getTimer()->getTime();
			f32 dt = (f32)(now - lastFrame) / 1000.0f;
			lastFrame = now;
			dt = std::clamp(dt, 0.0f, 0.05f);
			update(now, dt);
			render(now);
		}
		cleanup();
		return 0;
	}

private:
	IrrlichtDevice* device = nullptr;
	IVideoDriver* driver = nullptr;
	IGUIEnvironment* env = nullptr;
	std::vector<CGUITTFont*> ownedFonts;
	ITexture* bg = nullptr;

	Text uiFont;     // textos de menu/botoes (12 base)
	Text titleFont;  // titulo da janela (12 base, "bold")
	Text smallFont;  // detalhes (10 base)

	std::wstring toastText;
	u32 toastUntil = 0;

	s32 mouseX = 0;
	s32 mouseY = 0;
	bool clicked = false;
	s32 clickX = 0;
	s32 clickY = 0;
	bool escapePressed = false;
	u32 lastFrame = 0;

	// Layout em pixels de dispositivo, recalculado a cada frame.
	recti menuRect;
	recti menuButtons[MENU_COUNT];
	recti topItems[TOP_COUNT];
	recti settingsRect;
	recti topBarRect;
	s32 menuBaseWidth = 280;
	f32 btnAnim[MENU_COUNT] = {};
	f32 settingsAnim = 0.0f;
	f32 topAnim[TOP_COUNT] = {};
	s32 hoverMenu = -1;
	s32 hoverSettings = -1;
	s32 hoverTop = -1;

	// Escalas equivalentes as do jogo.
	f32 wsx = 1.0f;
	f32 wsy = 1.0f;

	static s32 S(f32 base) { return (s32)std::lround(base * DPI); }

	// Resize (tela cheia): multiplica por window_scale e por dpi.
	recti ResizeRect(s32 x, s32 y, s32 x2, s32 y2) const {
		return recti((s32)std::lround(x * wsx * DPI), (s32)std::lround(y * wsy * DPI),
			(s32)std::lround(x2 * wsx * DPI), (s32)std::lround(y2 * wsy * DPI));
	}

	// ResizeWin: mantem o tamanho-base e recentraliza (mesma logica de Game::ResizeWin).
	recti ResizeWinRect(s32 x, s32 y, s32 x2, s32 y2) const {
		const s32 sx = x2 - x;
		const s32 sy = y2 - y;
		const f32 X = (x + sx * 0.5f) * wsx - sx * 0.5f;
		const f32 Y = (y + sy * 0.5f) * wsy - sy * 0.5f;
		return recti((s32)std::lround(X * DPI), (s32)std::lround(Y * DPI),
			(s32)std::lround((X + sx) * DPI), (s32)std::lround((Y + sy) * DPI));
	}

	bool create() {
		SIrrlichtCreationParameters params;
		params.DriverType = EDT_OPENGL;
		params.WindowSize = dimension2d<u32>((u32)WIN_W, (u32)WIN_H);
		params.Bits = 32;
		params.Vsync = true;
		params.Stencilbuffer = false;
		params.EventReceiver = this;
		params.WindowResizable = true;
		params.LoggingLevel = ELL_WARNING;

		const u32 aaValues[] = { 8, 4, 0 };
		for(const u32 aa : aaValues) {
			params.AntiAlias = aa;
			device = createDeviceEx(params);
			if(device)
				break;
		}
		if(!device) {
			std::fprintf(stderr, "Falha ao criar a janela OpenGL do Irrlicht.\\n");
			return false;
		}

		device->setWindowCaption(L"YU-Gi-OH BR CLASSICO-FB 0.9 beta");
		driver = device->getVideoDriver();
		env = device->getGUIEnvironment();
		loadFonts();
		loadBackground();
		return true;
	}

	void loadFonts() {
		io::path fontPath = findAsset(device->getFileSystem(), "fonts/NotoSansJP-Regular.otf");
		if(fontPath.empty()) {
			const io::path fallbacks[] = {
				io::path("/usr/share/fonts/TTF/OpenSans-Regular.ttf"),
				io::path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
			};
			for(const auto& candidate : fallbacks) {
				if(device->getFileSystem()->existFile(candidate)) {
					fontPath = candidate;
					break;
				}
			}
		}
		if(fontPath.empty()) {
			std::fprintf(stderr, "Aviso: fonte nao encontrada; usando a fonte embutida.\n");
		} else {
			std::fprintf(stderr, "Fonte: %s\n", fontPath.c_str());
		}

		CGUITTFont::FallbackFonts noFallback;
		auto load = [&](u32 size) -> IGUIFont* {
			auto* font = CGUITTFont::createTTFont(device, env,
				CGUITTFont::FontInfo(fontPath.c_str(), size),
				noFallback.begin(), noFallback.end(), true, true);
			if(font)
				ownedFonts.push_back(font);
			return font;
		};

		uiFont.font = load((u32)std::lround(12 * DPI));
		titleFont.font = load((u32)std::lround(12 * DPI));
		smallFont.font = load((u32)std::lround(10 * DPI));

		IGUIFont* fallback = env->getBuiltInFont();
		for(Text* t : { &uiFont, &titleFont, &smallFont })
			if(!t->font)
				t->font = fallback;
	}

	void loadBackground() {
		const io::path candidates[] = {
			io::path("textures/bg_menu.png"),
			io::path("textures/bg.png"),
		};
		for(const auto& relative : candidates) {
			const io::path found = findAsset(device->getFileSystem(), relative);
			if(found.empty())
				continue;
			bg = driver->getTexture(found);
			if(bg) {
				std::fprintf(stderr, "Fundo: %s\n", found.c_str());
				return;
			}
		}
		std::fprintf(stderr, "Aviso: fundo bg_menu.png nao encontrado; usando gradiente.\n");
	}

	void cleanup() {
		for(auto* font : ownedFonts)
			font->drop();
		ownedFonts.clear();
		if(device) {
			device->drop();
			device = nullptr;
		}
	}

	void computeLayout() {
		const dimension2d<u32> screen = driver->getScreenSize();
		wsx = (f32)screen.Width / (1024.0f * DPI);
		wsy = (f32)screen.Height / (640.0f * DPI);

		// mainMenuWidth = max(280, largura do titulo de versao + 15) — igual ao jogo.
		const wchar_t* version = L"YU-Gi-OH BR CLASSICO-FB 0.9 beta";
		const f32 titleBaseW = (f32)titleFont.width(version) / DPI;
		menuBaseWidth = std::max(280, (s32)std::lround(titleBaseW) + 15);

		const s32 left = 510 - menuBaseWidth / 2;
		const s32 right = 510 + menuBaseWidth / 2;
		menuRect = ResizeWinRect(left, 200, right, 450);

		for(int i = 0; i < MENU_COUNT; ++i) {
			const s32 off = i * 35;
			menuButtons[i] = recti(
				menuRect.UpperLeftCorner.X + S(10.0f),
				menuRect.UpperLeftCorner.Y + S((f32)(30 + off)),
				menuRect.UpperLeftCorner.X + S((f32)(menuBaseWidth - 10)),
				menuRect.UpperLeftCorner.Y + S((f32)(60 + off)));
		}

		// Barra de menu superior: altura = altura da fonte + 5, itens com padding 20.
		const s32 barH = (s32)uiFont.height() + 5;
		topBarRect = recti(0, 0, (s32)screen.Width, barH);
		s32 x = 0;
		for(int i = 0; i < TOP_COUNT; ++i) {
			const s32 w = (s32)uiFont.width(TOP_ITEMS[i]) + 20;
			topItems[i] = recti(x, 0, x + w, barH);
			x += w;
		}

		settingsRect = ResizeWinRect(0, 610, 30, 640);
	}

	void update(u32 now, f32 dt) {
		computeLayout();

		hoverMenu = -1;
		hoverSettings = -1;
		hoverTop = -1;
		const position2di mouse(mouseX, mouseY);
		for(int i = 0; i < MENU_COUNT; ++i) {
			if(menuButtons[i].isPointInside(mouse)) {
				hoverMenu = i;
				break;
			}
		}
		if(settingsRect.isPointInside(mouse))
			hoverSettings = 0;
		for(int i = 0; i < TOP_COUNT; ++i) {
			if(topItems[i].isPointInside(mouse)) {
				hoverTop = i;
				break;
			}
		}

		const f32 speed = std::min(1.0f, dt * 16.0f);
		for(int i = 0; i < MENU_COUNT; ++i)
			btnAnim[i] += (((hoverMenu == i) ? 1.0f : 0.0f) - btnAnim[i]) * speed;
		settingsAnim += (((hoverSettings == 0) ? 1.0f : 0.0f) - settingsAnim) * speed;
		for(int i = 0; i < TOP_COUNT; ++i)
			topAnim[i] += (((hoverTop == i) ? 1.0f : 0.0f) - topAnim[i]) * speed;

		if(clicked) {
			clicked = false;
			const position2di pt(clickX, clickY);
			bool handled = false;
			for(int i = 0; i < MENU_COUNT; ++i) {
				if(!menuButtons[i].isPointInside(pt))
					continue;
				handled = true;
				if(MENU_ITEMS[i].action == MA_EXIT) {
					device->closeDevice();
					return;
				}
				showToast(std::wstring(L"Prévia visual: ") + MENU_ITEMS[i].label +
					L" (mesma posição da tela real)", now);
				break;
			}
			if(!handled && settingsRect.isPointInside(pt)) {
				handled = true;
				showToast(L"Prévia visual: Configurações", now);
			}
			if(!handled) {
				for(int i = 0; i < TOP_COUNT; ++i) {
					if(topItems[i].isPointInside(pt)) {
						if(i == 1) {
							// "Sobre": mostra referências do Project Ignis (sem o YU-Gi-OH BR)
							showToast(L"Prévia visual: Sobre - Project Ignis: EDOPro\nCopyright (C) 2020-2026 Edoardo Lolletti e outros\nCard scripts e recursos por Project Ignis.", now);
						} else {
							showToast(std::wstring(L"Prévia visual: ") + TOP_ITEMS[i], now);
						}
						break;
					}
				}
			}
		}

		if(escapePressed) {
			escapePressed = false;
			device->closeDevice();
		}
	}

	void showToast(const std::wstring& text, u32 now) {
		toastText = text;
		toastUntil = now + 2600;
	}

	void render(u32 now) {
		driver->beginScene(true, true, rgb(5, 8, 16));
		drawBackground();
		drawTopBar();
		drawMenu();
		drawSettings();
		drawStatus();
		drawToast(now);
		driver->endScene();
	}

	// Fundo: a imagem real do jogo, esticada (como DrawBackImage), com vinheta
	// e uma leve lavagem navy para casar com a paleta nova. Nada muda de lugar.
	void drawBackground() {
		const dimension2d<u32> screen = driver->getScreenSize();
		const s32 W = (s32)screen.Width;
		const s32 H = (s32)screen.Height;
		Canvas c{ driver };

		if(bg) {
			const dimension2d<u32> src = bg->getOriginalSize();
			driver->draw2DImage(bg, recti(0, 0, W, H),
				recti(0, 0, (s32)src.Width, (s32)src.Height), nullptr, nullptr, true);
		} else {
			c.gradientRect(recti(0, 0, W, H), rgb(10, 14, 26), rgb(10, 14, 26), rgb(4, 7, 14), rgb(4, 7, 14));
		}

		// Lavagem navy sutil para unificar a paleta (mantem o desenho do fundo).
		c.rect(recti(0, 0, W, H), SColor(30, 14, 26, 48));

		// Vinheta nas bordas.
		const s32 vx = (s32)(W * 0.16f);
		const s32 vy = (s32)(H * 0.18f);
		c.gradientRect(recti(0, 0, W, vy), rgb(0, 0, 0, 130), rgb(0, 0, 0, 130), rgb(0, 0, 0, 0), rgb(0, 0, 0, 0));
		c.gradientRect(recti(0, H - vy, W, H), rgb(0, 0, 0, 0), rgb(0, 0, 0, 0), rgb(0, 0, 0, 150), rgb(0, 0, 0, 150));
		c.gradientRect(recti(0, 0, vx, H), rgb(0, 0, 0, 120), rgb(0, 0, 0, 0), rgb(0, 0, 0, 120), rgb(0, 0, 0, 0));
		c.gradientRect(recti(W - vx, 0, W, H), rgb(0, 0, 0, 0), rgb(0, 0, 0, 120), rgb(0, 0, 0, 0), rgb(0, 0, 0, 120));
	}

	void drawTopBar() {
		Canvas c{ driver };
		c.gradientRect(topBarRect, rgb(6, 9, 18, 150), rgb(6, 9, 18, 150),
			rgb(6, 9, 18, 90), rgb(6, 9, 18, 90));
		c.line(position2di(0, topBarRect.LowerRightCorner.Y - 1),
			position2di(topBarRect.LowerRightCorner.X, topBarRect.LowerRightCorner.Y - 1),
			rgb(40, 52, 80, 120));

		for(int i = 0; i < TOP_COUNT; ++i) {
			const f32 t = topAnim[i];
			if(t > 0.01f)
				c.rounded(topItems[i], 4, withAlpha(COL_CYAN, (u32)(22 * t)));
			uiFont.left(TOP_ITEMS[i], topItems[i].UpperLeftCorner.X + 10, topItems[i].UpperLeftCorner.Y,
				topItems[i].getHeight(), topItems[i].getWidth() - 12,
				mix(rgb(178, 192, 214), rgb(255, 255, 255), t));
		}
	}

	void drawMenu() {
		Canvas c{ driver };
		const recti& p = menuRect;
		const s32 radius = 10;

		// Sombra projetada.
		for(int i = 12; i >= 1; --i) {
			recti s = p;
			s.UpperLeftCorner.X -= i;
			s.UpperLeftCorner.Y -= i - 2;
			s.LowerRightCorner.X += i;
			s.LowerRightCorner.Y += i + 3;
			c.rounded(s, radius + i, SColor(9, 0, 0, 0));
		}

		// Corpo do painel: borda preenchida + interior em gradiente.
		c.rounded(p, radius, COL_PANEL_BORDER);
		recti panelInner = p;
		panelInner.UpperLeftCorner.X += 1;
		panelInner.UpperLeftCorner.Y += 1;
		panelInner.LowerRightCorner.X -= 1;
		panelInner.LowerRightCorner.Y -= 1;
		c.roundedGradient(panelInner, radius - 1, COL_PANEL_TOP, COL_PANEL_BOTTOM);

		// Faixa de titulo (mesmo topo, apenas repintado).
		const s32 titleH = S(26.0f);
		const recti titleRect(p.UpperLeftCorner.X + 1, p.UpperLeftCorner.Y + 1,
			p.LowerRightCorner.X - 1, p.UpperLeftCorner.Y + titleH);
		c.rounded(titleRect, radius - 1, rgb(9, 14, 26, 235));
		c.rect(recti(titleRect.UpperLeftCorner.X, titleRect.getCenter().Y,
			titleRect.LowerRightCorner.X, titleRect.LowerRightCorner.Y), rgb(9, 14, 26, 235));
		c.line(position2di(p.UpperLeftCorner.X + 1, p.UpperLeftCorner.Y + titleH),
			position2di(p.LowerRightCorner.X - 1, p.UpperLeftCorner.Y + titleH), rgb(34, 46, 72));
		c.line(position2di(p.UpperLeftCorner.X + S(10.0f), p.UpperLeftCorner.Y + titleH + 1),
			position2di(p.UpperLeftCorner.X + S(90.0f), p.UpperLeftCorner.Y + titleH + 1), withAlpha(COL_GOLD, 140));

		const wchar_t* version = L"YU-Gi-OH BR CLASSICO-FB 0.9 beta";
		static bool loggedTitle = false;
		if(!loggedTitle) {
			std::fprintf(stderr, "Titulo desenhado no menu: %ls\n", version);
			loggedTitle = true;
		}
		titleFont.left(version, p.UpperLeftCorner.X + S(10.0f), p.UpperLeftCorner.Y,
			titleH, p.getWidth() - S(20.0f), COL_GOLD, true);

		for(int i = 0; i < MENU_COUNT; ++i)
			drawButton(menuButtons[i], MENU_ITEMS[i], btnAnim[i]);
	}

	void drawButton(const recti& r, const MenuItem& item, f32 t) {
		Canvas c{ driver };
		const bool danger = item.action == MA_EXIT;
		const SColor accent = danger ? COL_RUBY : COL_CYAN;

		if(t > 0.01f) {
			for(int i = 1; i <= 3; ++i) {
				recti g = r;
				g.UpperLeftCorner.X -= i * 2;
				g.UpperLeftCorner.Y -= i * 2;
				g.LowerRightCorner.X += i * 2;
				g.LowerRightCorner.Y += i * 2;
				c.rounded(g, 6 + i * 2, withAlpha(accent, (u32)(t * (20 - i * 4))));
			}
		}

		const SColor fill = mix(COL_BTN_TOP, COL_BTN_HOVER, t);
		const SColor border = mix(COL_BTN_BORDER, accent, t);
		c.rounded(r, 6, border);
		recti inner = r;
		inner.UpperLeftCorner.X += 1;
		inner.UpperLeftCorner.Y += 1;
		inner.LowerRightCorner.X -= 1;
		inner.LowerRightCorner.Y -= 1;
		c.rounded(inner, 5, fill);

		// Texto centralizado, exatamente como o botao do jogo.
		uiFont.center(item.label, r, mix(COL_TEXT, rgb(255, 255, 255), t));
	}

	void drawSettings() {
		Canvas c{ driver };
		const recti& r = settingsRect;
		const position2di center = r.getCenter();
		const s32 boxR = std::max(6, std::min(r.getWidth(), r.getHeight()) / 2);
		const SColor accent = COL_CYAN;

		if(settingsAnim > 0.01f) {
			c.circle(center, boxR + (s32)(3 * settingsAnim), withAlpha(accent, (u32)(26 * settingsAnim)));
		}
		c.circle(center, boxR, mix(rgb(14, 20, 34), rgb(24, 34, 56), settingsAnim));
		c.circle(center, boxR, rgb(38, 50, 78));
		c.circle(center, boxR - 1, mix(rgb(12, 18, 30), rgb(20, 30, 48), settingsAnim));

		// Engrenagem desenhada (sem textura externa).
		const s32 gearR = std::max(6, boxR - 6);
		const SColor gearColor = mix(rgb(168, 184, 208), accent, settingsAnim);
		for(int k = 0; k < 8; ++k) {
			const f32 a = (f32)k * PI_F / 4.0f;
			const position2di tooth(center.X + (s32)std::lround(std::cos(a) * gearR),
				center.Y + (s32)std::lround(std::sin(a) * gearR));
			c.rotatedSquare(tooth, std::max(2, gearR / 4), a, gearColor);
		}
		c.circle(center, std::max(4, gearR - 1), gearColor);
		c.circle(center, std::max(2, gearR / 2), rgb(12, 18, 30));
	}

	void drawStatus() {
		const dimension2d<u32> screen = driver->getScreenSize();
		const s32 W = (s32)screen.Width;
		const s32 H = (s32)screen.Height;
		const s32 pad = 12;
		const s32 h = (s32)smallFont.height();
		smallFont.right(L"Prévia visual • mesmo layout do EDOPro", W - pad, H - h - pad, h, rgb(150, 160, 178, 200));
	}

	void drawToast(u32 now) {
		if(toastText.empty() || now >= toastUntil)
			return;
		Canvas c{ driver };
		const u32 remain = toastUntil - now;
		const f32 fade = remain < 400 ? (f32)remain / 400.0f : 1.0f;
		const auto screen = driver->getScreenSize();
		const s32 tw = (s32)uiFont.width(toastText.c_str()) + 48;
		const s32 th = S(30.0f);
		const s32 cx = (s32)screen.Width / 2;
		const s32 y = (s32)screen.Height - th - S(54.0f);
		const recti r(cx - tw / 2, y, cx + tw / 2, y + th);

		c.rounded(recti(r.UpperLeftCorner.X - 2, r.UpperLeftCorner.Y + 3,
			r.LowerRightCorner.X + 2, r.LowerRightCorner.Y + 3), th / 2, SColor((u32)(80 * fade), 0, 0, 0));
		c.roundedBorder(r, th / 2, withAlpha(rgb(14, 24, 40), (u32)(245 * fade)),
			withAlpha(COL_CYAN, (u32)(160 * fade)));
		c.circle(position2di(r.UpperLeftCorner.X + 16, r.getCenter().Y), 3,
			withAlpha(COL_CYAN, (u32)(255 * fade)));
		uiFont.left(toastText.c_str(), r.UpperLeftCorner.X + 26, r.UpperLeftCorner.Y,
			r.getHeight(), r.getWidth() - 36, withAlpha(rgb(226, 240, 246), (u32)(255 * fade)));
	}
};

} // namespace

int main() {
	MockupApp app;
	return app.run();
}
