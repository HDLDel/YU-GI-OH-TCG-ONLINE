// -----------------------------------------------------------------------------
// EDOPro - Prévia visual do novo tema (mockup nativo em Irrlicht)
//
// Este executável NÃO é o jogo. É uma demonstração isolada da linguagem visual
// proposta para os menus do EDOPro: superfícies em navy mineral, dourado suave,
// acentos ciano/rubi, tipografia limpa, cantos arredondados e estados de hover.
//
// Usa o Irrlicht e a fonte já presentes no repositório. Nenhuma textura externa
// é necessária: todo o desenho é feito com primitivas 2D.
// -----------------------------------------------------------------------------

#include <irrlicht.h>
#include "CGUITTFont/CGUITTFont.h"

#include <algorithm>
#include <cmath>
#include <cstdio>
#include <string>
#include <vector>

using namespace irr;
using namespace core;
using namespace video;
using namespace gui;
using namespace scene;

namespace {

constexpr f32 PI_F = 3.14159265358979323846f;
constexpr int MENU_COUNT = 7;

// -----------------------------------------------------------------------------
// Cores base (DESIGN.md: navy mineral, grafite, dourado, ciano e rubi)
// -----------------------------------------------------------------------------
SColor rgb(u32 r, u32 g, u32 b, u32 a = 255) { return SColor(a, r, g, b); }
SColor withAlpha(SColor c, u32 a) { return SColor(a, c.getRed(), c.getGreen(), c.getBlue()); }
SColor mix(SColor a, SColor b, f32 t) {
	t = std::clamp(t, 0.0f, 1.0f);
	auto m = [t](u32 x, u32 y) {
		return (u32)std::lround((f32)x + ((f32)y - (f32)x) * t);
	};
	return SColor(m(a.getAlpha(), b.getAlpha()), m(a.getRed(), b.getRed()),
		m(a.getGreen(), b.getGreen()), m(a.getBlue(), b.getBlue()));
}

const SColor COL_BG_TOP = rgb(8, 12, 24);
const SColor COL_BG_BOTTOM = rgb(4, 7, 14);
const SColor COL_PANEL_TOP = rgb(19, 27, 46);
const SColor COL_PANEL_BOTTOM = rgb(13, 20, 36);
const SColor COL_PANEL_BORDER = rgb(43, 56, 84);
const SColor COL_TEXT = rgb(216, 226, 242);
const SColor COL_TEXT_MUTED = rgb(132, 148, 178);
const SColor COL_TEXT_DIM = rgb(100, 116, 144);
const SColor COL_GOLD = rgb(226, 186, 108);
const SColor COL_CYAN = rgb(56, 225, 255);
const SColor COL_CYAN_DARK = rgb(14, 165, 210);
const SColor COL_RUBY = rgb(255, 92, 122);
const SColor COL_RUBY_DARK = rgb(120, 32, 52);

// -----------------------------------------------------------------------------
// Canvas: desenho 2D com polígonos preenchidos e gradientes por vértice.
// O draw2DPolygon do Irrlicht desenha apenas contorno, por isso usamos
// draw2DVertexPrimitiveList para conseguir cantos arredondados de verdade.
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

	static std::vector<position2di> roundedPoints(const recti& r, s32 radius, s32 segments = 7) {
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

	void rounded(const recti& r, s32 radius, SColor color) {
		polygon(roundedPoints(r, radius), color);
	}

	void roundedGradient(const recti& r, s32 radius, SColor top, SColor bottom) {
		polygonGradient(roundedPoints(r, radius), top, bottom,
			r.UpperLeftCorner.Y, r.LowerRightCorner.Y);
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

	void radialGlow(position2di c, s32 radius, SColor inner, SColor outer, s32 segments = 48) {
		if(radius <= 0)
			return;
		std::vector<S3DVertex> verts;
		verts.reserve(segments + 1);
		verts.emplace_back((f32)c.X, (f32)c.Y, 0.0f, 0.0f, 0.0f, 1.0f, inner, 0.0f, 0.0f);
		for(s32 i = 0; i <= segments; ++i) {
			const f32 a = 2.0f * PI_F * (f32)i / (f32)segments;
			verts.emplace_back((f32)c.X + std::cos(a) * radius, (f32)c.Y + std::sin(a) * radius,
				0.0f, 0.0f, 0.0f, 1.0f, outer, 0.0f, 0.0f);
		}
		std::vector<u16> idx;
		idx.reserve(segments * 3);
		for(s32 i = 1; i <= segments; ++i) {
			idx.push_back(0);
			idx.push_back((u16)i);
			idx.push_back((u16)(i + 1));
		}
		triangles(verts, idx);
	}

	void diamond(position2di c, s32 radius, SColor color) {
		if(radius <= 0)
			return;
		polygon({ { c.X, c.Y - radius }, { c.X + radius, c.Y }, { c.X, c.Y + radius }, { c.X - radius, c.Y } }, color);
	}

	void rect(const recti& r, SColor color) { d->draw2DRectangle(color, r); }
	void gradientRect(const recti& r, SColor tl, SColor tr, SColor bl, SColor br) {
		d->draw2DRectangle(r, tl, tr, bl, br);
	}
	void line(position2di a, position2di b, SColor color) { d->draw2DLine(a, b, color); }
};

// -----------------------------------------------------------------------------
// Tipografia
// -----------------------------------------------------------------------------
struct Text {
	IGUIFont* font = nullptr;

	void draw(const wchar_t* text, const recti& r, SColor color,
		bool hcenter = false, bool vcenter = true, bool bold = false) const {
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

	void left(const wchar_t* text, s32 x, s32 y, s32 h, s32 maxWidth, SColor color, bool bold = false) const {
		draw(text, recti(x, y, x + maxWidth, y + h), color, false, true, bold);
	}
	void right(const wchar_t* text, s32 xRight, s32 y, s32 h, SColor color, bool bold = false) const {
		const s32 w = (s32)width(text);
		draw(text, recti(xRight - w, y, xRight, y + h), color, false, true, bold);
	}
	void center(const wchar_t* text, const recti& r, SColor color, bool bold = false) const {
		draw(text, r, color, true, true, bold);
	}
};

// -----------------------------------------------------------------------------
// Itens do menu
// -----------------------------------------------------------------------------
enum MenuAction {
	MA_ONLINE,
	MA_LAN,
	MA_AI,
	MA_REPLAY,
	MA_DECK,
	MA_SETTINGS,
	MA_EXIT,
};

struct MenuItem {
	const wchar_t* label;
	MenuAction action;
	bool primary;
	bool danger;
};

const MenuItem MENU_ITEMS[MENU_COUNT] = {
	{ L"Jogar Online", MA_ONLINE, true, false },
	{ L"Duelo LAN", MA_LAN, false, false },
	{ L"Duelo com IA", MA_AI, false, false },
	{ L"Replays", MA_REPLAY, false, false },
	{ L"Editor de Decks", MA_DECK, false, false },
	{ L"Configura\u00e7\u00f5es", MA_SETTINGS, false, false },
	{ L"Sair", MA_EXIT, false, true },
};

struct Layout {
	recti header;
	recti menuPanel;
	recti boardPanel;
	recti statusBar;
	recti menuButtons[MENU_COUNT];
	recti modalPanel;
	recti modalCancel;
	recti modalExit;
	bool showBoard = true;
};

Layout computeLayout(const dimension2d<u32>& screen) {
	Layout L;
	const s32 W = (s32)screen.Width;
	const s32 H = (s32)screen.Height;

	const s32 headerH = std::clamp(H / 10, 64, 78);
	const s32 statusH = std::clamp(H / 18, 38, 48);
	L.header = recti(0, 0, W, headerH);
	L.statusBar = recti(0, H - statusH, W, H);

	const s32 pad = std::clamp(W / 40, 18, 32);
	const s32 contentTop = headerH + pad;
	const s32 contentBottom = H - statusH - pad;
	const s32 contentH = std::max(200, contentBottom - contentTop);

	const s32 menuW = std::clamp((s32)(W * 0.32f), 330, 420);
	s32 panelH = std::min(contentH, 580);
	panelH = std::max(panelH, 400);
	const s32 panelY = contentTop + (contentH - panelH) / 2;

	L.showBoard = W >= 1000;
	if(L.showBoard) {
		const s32 gap = std::clamp(W / 60, 18, 28);
		L.menuPanel = recti(pad, panelY, pad + menuW, panelY + panelH);
		const s32 boardX = L.menuPanel.LowerRightCorner.X + gap;
		L.boardPanel = recti(boardX, panelY, W - pad, panelY + panelH);
	} else {
		L.menuPanel = recti((W - menuW) / 2, panelY, (W + menuW) / 2, panelY + panelH);
		L.boardPanel = recti(0, 0, 0, 0);
	}

	// Bloco de botões
	const s32 innerPad = 22;
	const s32 headerBlock = 120;
	const s32 bottomPad = 22;
	const s32 available = std::max(120, L.menuPanel.getHeight() - headerBlock - bottomPad);
	const s32 gap = 9;
	s32 btnH = (available - gap * (MENU_COUNT - 1)) / MENU_COUNT;
	btnH = std::clamp(btnH, 34, 48);
	const s32 total = btnH * MENU_COUNT + gap * (MENU_COUNT - 1);
	const s32 startY = L.menuPanel.UpperLeftCorner.Y + headerBlock + std::max(0, (available - total) / 2);
	const s32 x1 = L.menuPanel.UpperLeftCorner.X + innerPad;
	const s32 x2 = L.menuPanel.LowerRightCorner.X - innerPad;
	for(int i = 0; i < MENU_COUNT; ++i) {
		const s32 y1 = startY + i * (btnH + gap);
		L.menuButtons[i] = recti(x1, y1, x2, y1 + btnH);
	}

	// Modal de confirmação
	const s32 mw = std::min(W - 80, 480);
	const s32 mh = 268;
	const s32 mx = (W - mw) / 2;
	const s32 my = (H - mh) / 2;
	L.modalPanel = recti(mx, my, mx + mw, my + mh);
	const s32 bw = 150;
	const s32 bh = 44;
	const s32 bgap = 12;
	const s32 by = L.modalPanel.LowerRightCorner.Y - 22 - bh;
	L.modalExit = recti(L.modalPanel.LowerRightCorner.X - 22 - bw, by,
		L.modalPanel.LowerRightCorner.X - 22, by + bh);
	L.modalCancel = recti(L.modalExit.UpperLeftCorner.X - bgap - bw, by,
		L.modalExit.UpperLeftCorner.X - bgap, by + bh);

	return L;
}

// -----------------------------------------------------------------------------
// Aplicação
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

	Text logoFont;
	Text h1Font;
	Text h2Font;
	Text bodyFont;
	Text smallFont;
	Text tinyFont;
	Text buttonFont;
	Text lpFont;

	Layout layout;
	f32 menuAnim[MENU_COUNT] = {};
	f32 cancelAnim = 0.0f;
	f32 exitAnim = 0.0f;
	int hoverMenu = -1;
	int hoverModal = -1;

	bool modalOpen = false;
	std::wstring toastText;
	u32 toastUntil = 0;

	s32 mouseX = 0;
	s32 mouseY = 0;
	bool clicked = false;
	s32 clickX = 0;
	s32 clickY = 0;
	bool escapePressed = false;
	u32 lastFrame = 0;

	bool create() {
		SIrrlichtCreationParameters params;
		params.DriverType = EDT_OPENGL;
		params.WindowSize = dimension2d<u32>(1280, 800);
		params.Bits = 32;
		params.Vsync = true;
		params.Stencilbuffer = false;
		params.EventReceiver = this;
		params.WindowCaption = "YU-GI-OH! TCG ONLINE - Visual Preview";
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
			std::fprintf(stderr, "Falha ao criar a janela OpenGL do Irrlicht.\n");
			return false;
		}

		driver = device->getVideoDriver();
		env = device->getGUIEnvironment();
		loadFonts();
		return true;
	}

	void loadFonts() {
		const io::path candidates[] = {
			io::path("fonts/NotoSansJP-Regular.otf"),
			io::path("../fonts/NotoSansJP-Regular.otf"),
			io::path("../../fonts/NotoSansJP-Regular.otf"),
			io::path("/usr/share/fonts/TTF/OpenSans-Regular.ttf"),
			io::path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
		};
		io::path fontPath;
		for(const auto& candidate : candidates) {
			if(device->getFileSystem()->existFile(candidate)) {
				fontPath = candidate;
				break;
			}
		}
		if(fontPath.empty()) {
			fontPath = candidates[0];
			std::fprintf(stderr, "Aviso: fonte nao encontrada; usando a fonte embutida do Irrlicht.\n");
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

		logoFont.font = load(22);
		h1Font.font = load(30);
		h2Font.font = load(22);
		bodyFont.font = load(16);
		smallFont.font = load(12);
		tinyFont.font = load(10);
		buttonFont.font = load(17);
		lpFont.font = load(26);

		IGUIFont* fallback = env->getBuiltInFont();
		auto fix = [fallback](Text& t) { if(!t.font) t.font = fallback; };
		fix(logoFont);
		fix(h1Font);
		fix(h2Font);
		fix(bodyFont);
		fix(smallFont);
		fix(tinyFont);
		fix(buttonFont);
		fix(lpFont);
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

	void update(u32 now, f32 dt) {
		layout = computeLayout(driver->getScreenSize());

		hoverMenu = -1;
		hoverModal = -1;
		const position2di mouse(mouseX, mouseY);
		if(modalOpen) {
			if(layout.modalCancel.isPointInside(mouse))
				hoverModal = 0;
			else if(layout.modalExit.isPointInside(mouse))
				hoverModal = 1;
		} else {
			for(int i = 0; i < MENU_COUNT; ++i) {
				if(layout.menuButtons[i].isPointInside(mouse)) {
					hoverMenu = i;
					break;
				}
			}
		}

		const f32 speed = std::min(1.0f, dt * 16.0f);
		for(int i = 0; i < MENU_COUNT; ++i) {
			const f32 target = (hoverMenu == i) ? 1.0f : 0.0f;
			menuAnim[i] += (target - menuAnim[i]) * speed;
		}
		cancelAnim += ((hoverModal == 0 ? 1.0f : 0.0f) - cancelAnim) * speed;
		exitAnim += ((hoverModal == 1 ? 1.0f : 0.0f) - exitAnim) * speed;

		if(clicked) {
			clicked = false;
			const position2di pt(clickX, clickY);
			if(modalOpen) {
				if(layout.modalExit.isPointInside(pt)) {
					device->closeDevice();
					return;
				}
				if(layout.modalCancel.isPointInside(pt) || !layout.modalPanel.isPointInside(pt)) {
					modalOpen = false;
					return;
				}
			} else {
				for(int i = 0; i < MENU_COUNT; ++i) {
					if(!layout.menuButtons[i].isPointInside(pt))
						continue;
					if(MENU_ITEMS[i].action == MA_EXIT) {
						modalOpen = true;
					} else {
						toastText = std::wstring(L"Em breve: ") + MENU_ITEMS[i].label;
						toastUntil = now + 2400;
					}
					break;
				}
			}
		}

		if(escapePressed) {
			escapePressed = false;
			modalOpen = !modalOpen;
		}
	}

	void render(u32 now) {
		driver->beginScene(true, true, rgb(5, 8, 16));
		drawBackground();
		drawHeader();
		drawMenu();
		if(layout.showBoard)
			drawBoard();
		drawStatusBar();
		drawToast(now);
		if(modalOpen)
			drawModal();
		driver->endScene();
	}

	void drawBackground() {
		const auto& screen = driver->getScreenSize();
		const s32 W = (s32)screen.Width;
		const s32 H = (s32)screen.Height;
		Canvas c{ driver };

		c.gradientRect(recti(0, 0, W, H), COL_BG_TOP, COL_BG_TOP, COL_BG_BOTTOM, COL_BG_BOTTOM);
		c.radialGlow(position2di(W / 2, -H / 5), (s32)(W * 0.72f),
			rgb(34, 86, 160, 30), rgb(34, 86, 160, 0), 56);
		c.radialGlow(position2di((s32)(W * 0.82f), H + H / 8), (s32)(W * 0.42f),
			rgb(120, 60, 90, 18), rgb(120, 60, 90, 0), 48);

		for(s32 y = 0; y < H; y += 64)
			c.line(position2di(0, y), position2di(W, y), SColor(8, 80, 110, 160));

		// Luz quente atrás do painel de menu
		c.radialGlow(position2di(layout.menuPanel.UpperLeftCorner.X + layout.menuPanel.getWidth() / 2,
						 layout.menuPanel.UpperLeftCorner.Y + 70),
			300, rgb(226, 186, 108, 20), rgb(226, 186, 108, 0), 48);
	}

	void drawHeader() {
		Canvas c{ driver };
		const recti& r = layout.header;
		const s32 W = r.getWidth();
		c.gradientRect(r, rgb(9, 13, 26), rgb(9, 13, 26), rgb(6, 9, 18), rgb(6, 9, 18));
		c.line(position2di(0, r.LowerRightCorner.Y - 1), position2di(W, r.LowerRightCorner.Y - 1), rgb(26, 36, 58));
		c.line(position2di(0, r.LowerRightCorner.Y - 2), position2di(W / 3, r.LowerRightCorner.Y - 2), withAlpha(COL_GOLD, 80));

		const s32 cy = r.getHeight() / 2;
		const s32 cx = 42;
		c.circle(position2di(cx, cy), 22, withAlpha(COL_GOLD, 190));
		c.circle(position2di(cx, cy), 19, rgb(10, 14, 24));
		c.diamond(position2di(cx, cy), 8, COL_GOLD);
		c.circle(position2di(cx + 14, cy - 14), 4, COL_CYAN);

		logoFont.left(L"YU-GI-OH!", 76, 8, 38, 360, COL_GOLD, true);
		smallFont.left(L"TCG ONLINE", 78, 38, 22, 360, rgb(190, 204, 228));

		const s32 pillH = 32;
		const s32 pillY = (r.getHeight() - pillH) / 2;
		const s32 right = W - 24;

		const s32 versionW = 92;
		const recti version(right - versionW, pillY, right, pillY + pillH);
		c.roundedBorder(version, 16, rgb(12, 18, 32), rgb(32, 44, 70));
		smallFont.center(L"v41.0.2", version, COL_TEXT_MUTED);

		const s32 onlineW = 158;
		const recti online(version.UpperLeftCorner.X - 12 - onlineW, pillY,
			version.UpperLeftCorner.X - 12, pillY + pillH);
		c.roundedBorder(online, 16, rgb(10, 26, 28), withAlpha(COL_CYAN, 110));
		c.circle(position2di(online.UpperLeftCorner.X + 18, pillY + pillH / 2), 4, COL_CYAN);
		smallFont.left(L"SERVIDOR ONLINE", online.UpperLeftCorner.X + 28, online.UpperLeftCorner.Y,
			pillH, online.getWidth() - 32, rgb(190, 235, 235));
	}

	void drawPanel(const recti& panel, s32 radius, SColor top, SColor bottom) {
		Canvas c{ driver };
		for(int i = 10; i >= 1; --i) {
			recti s = panel;
			s.UpperLeftCorner.X -= i;
			s.UpperLeftCorner.Y -= i - 2;
			s.LowerRightCorner.X += i;
			s.LowerRightCorner.Y += i + 2;
			c.rounded(s, radius + i, SColor(8, 0, 0, 0));
		}
		c.roundedGradient(panel, radius, top, bottom);
		c.rounded(panel, radius, COL_PANEL_BORDER);
		recti inner = panel;
		inner.UpperLeftCorner.X += 1;
		inner.UpperLeftCorner.Y += 1;
		inner.LowerRightCorner.X -= 1;
		inner.LowerRightCorner.Y -= 1;
		c.roundedGradient(inner, radius - 1, top, bottom);
		c.line(position2di(panel.UpperLeftCorner.X + radius, panel.UpperLeftCorner.Y + 1),
			position2di(panel.LowerRightCorner.X - radius, panel.UpperLeftCorner.Y + 1),
			SColor(55, 255, 255, 255));
	}

	void drawMenu() {
		Canvas c{ driver };
		const recti& p = layout.menuPanel;
		drawPanel(p, 18, COL_PANEL_TOP, COL_PANEL_BOTTOM);

		const s32 x = p.UpperLeftCorner.X + 22;
		const s32 right = p.LowerRightCorner.X - 22;
		tinyFont.left(L"MENU PRINCIPAL", x, p.UpperLeftCorner.Y + 22, 18, right - x, COL_GOLD);
		h1Font.left(L"Bem-vindo, Duelista", x, p.UpperLeftCorner.Y + 42, 40, right - x, COL_TEXT, true);
		smallFont.left(L"Escolha um modo de jogo para come\u00e7ar.", x, p.UpperLeftCorner.Y + 86, 20,
			right - x, COL_TEXT_MUTED);
		c.line(position2di(x, p.UpperLeftCorner.Y + 116), position2di(right, p.UpperLeftCorner.Y + 116), rgb(30, 42, 66));
		c.line(position2di(x, p.UpperLeftCorner.Y + 117), position2di(x + 120, p.UpperLeftCorner.Y + 117), withAlpha(COL_GOLD, 90));

		for(int i = 0; i < MENU_COUNT; ++i)
			drawMenuButton(layout.menuButtons[i], MENU_ITEMS[i], menuAnim[i]);
	}

	void drawMenuButton(const recti& r, const MenuItem& item, f32 t) {
		Canvas c{ driver };
		SColor normalFill, hoverFill, normalBorder, hoverBorder, normalText, hoverText, accent;
		if(item.primary) {
			normalFill = rgb(22, 180, 212);
			hoverFill = rgb(86, 235, 255);
			normalBorder = rgb(56, 225, 255);
			hoverBorder = rgb(170, 250, 255);
			normalText = rgb(4, 18, 26);
			hoverText = rgb(2, 12, 18);
			accent = rgb(4, 18, 26);
		} else if(item.danger) {
			normalFill = rgb(24, 18, 26);
			hoverFill = rgb(48, 26, 36);
			normalBorder = rgb(58, 36, 48);
			hoverBorder = COL_RUBY;
			normalText = rgb(242, 166, 184);
			hoverText = rgb(255, 235, 240);
			accent = COL_RUBY;
		} else {
			normalFill = rgb(18, 26, 44);
			hoverFill = rgb(27, 39, 66);
			normalBorder = rgb(38, 50, 77);
			hoverBorder = COL_CYAN;
			normalText = rgb(199, 210, 229);
			hoverText = rgb(255, 255, 255);
			accent = COL_CYAN;
		}

		if(item.primary) {
			for(int i = 1; i <= 3; ++i) {
				recti g = r;
				g.UpperLeftCorner.X -= i * 2;
				g.UpperLeftCorner.Y -= i * 2;
				g.LowerRightCorner.X += i * 2;
				g.LowerRightCorner.Y += i * 2;
				c.rounded(g, 12 + i * 2, withAlpha(COL_CYAN, (u32)(16 - i * 3 + t * 18)));
			}
		}
		if(t > 0.01f) {
			for(int i = 1; i <= 3; ++i) {
				recti g = r;
				g.UpperLeftCorner.X -= i * 2;
				g.UpperLeftCorner.Y -= i * 2;
				g.LowerRightCorner.X += i * 2;
				g.LowerRightCorner.Y += i * 2;
				c.rounded(g, 12 + i * 2, withAlpha(accent, (u32)(t * (18 - i * 4))));
			}
		}

		const SColor fill = mix(normalFill, hoverFill, t);
		const SColor border = mix(normalBorder, hoverBorder, t);
		const SColor text = mix(normalText, hoverText, t);

		c.rounded(r, 12, border);
		recti inner = r;
		inner.UpperLeftCorner.X += 1;
		inner.UpperLeftCorner.Y += 1;
		inner.LowerRightCorner.X -= 1;
		inner.LowerRightCorner.Y -= 1;
		c.rounded(inner, 11, fill);

		const s32 barH = std::max(10, r.getHeight() - 20);
		const recti bar(r.UpperLeftCorner.X + 10, r.UpperLeftCorner.Y + (r.getHeight() - barH) / 2,
			r.UpperLeftCorner.X + 13, r.UpperLeftCorner.Y + (r.getHeight() + barH) / 2);
		if(!item.primary)
			c.rounded(bar, 2, withAlpha(accent, (u32)(120 + 135 * t)));

		const s32 cy = r.UpperLeftCorner.Y + r.getHeight() / 2;
		if(item.primary) {
			c.polygon({ { r.UpperLeftCorner.X + 22, cy - 6 },
						  { r.UpperLeftCorner.X + 36, cy },
						  { r.UpperLeftCorner.X + 22, cy + 6 } },
				withAlpha(accent, 230));
		} else {
			c.diamond(position2di(r.UpperLeftCorner.X + 28, cy), 4, withAlpha(accent, 230));
		}

		buttonFont.left(item.label, r.UpperLeftCorner.X + 44, r.UpperLeftCorner.Y,
			r.getHeight(), r.getWidth() - 82, text);

		const SColor chev = withAlpha(text, 100 + (u32)(110 * t));
		const s32 chx = r.LowerRightCorner.X - 20;
		c.line(position2di(chx - 4, cy - 5), position2di(chx, cy), chev);
		c.line(position2di(chx, cy), position2di(chx - 4, cy + 5), chev);
	}

	void drawBoard() {
		Canvas c{ driver };
		const recti& p = layout.boardPanel;
		drawPanel(p, 18, COL_PANEL_TOP, COL_PANEL_BOTTOM);

		const s32 padX = 22;
		const s32 padY = 20;
		const s32 x1 = p.UpperLeftCorner.X + padX;
		const s32 x2 = p.LowerRightCorner.X - padX;
		s32 y = p.UpperLeftCorner.Y + padY;

		tinyFont.left(L"PR\u00c9VIA DO CAMPO", x1, y, 18, 300, COL_GOLD);
		const recti chip(x2 - 128, y - 2, x2, y + 22);
		c.roundedBorder(chip, 12, rgb(12, 22, 34), withAlpha(COL_CYAN, 90));
		tinyFont.center(L"DUELO R\u00c1PIDO", chip, rgb(170, 230, 240));

		const s32 railH = 44;
		const s32 contentTop = y + 34;
		const s32 contentBottom = p.LowerRightCorner.Y - padY;
		const recti opp(x1, contentTop, x2, contentTop + railH);
		const recti you(x1, contentBottom - railH, x2, contentBottom);
		drawPlayerRail(opp, false);
		drawPlayerRail(you, true);

		const recti boardArea(x1, opp.LowerRightCorner.Y + 12, x2, you.UpperLeftCorner.Y - 12);
		drawBoardSlots(boardArea);
	}

	void drawPlayerRail(const recti& r, bool local) {
		Canvas c{ driver };
		const SColor accent = local ? COL_CYAN : COL_RUBY;
		const SColor fill = local ? rgb(12, 24, 36) : rgb(28, 14, 22);
		const SColor border = local ? rgb(30, 58, 76) : rgb(66, 30, 44);
		c.roundedBorder(r, 10, fill, border);

		const s32 cy = r.UpperLeftCorner.Y + r.getHeight() / 2;
		const s32 ax = r.UpperLeftCorner.X + 24;
		c.circle(position2di(ax, cy), 15, withAlpha(accent, 70));
		c.circle(position2di(ax, cy), 12, local ? rgb(12, 54, 64) : rgb(64, 20, 30));
		tinyFont.center(local ? L"V" : L"O", recti(ax - 10, cy - 9, ax + 10, cy + 9), accent, true);

		tinyFont.left(local ? L"VOC\u00ca" : L"OPONENTE", ax + 20, r.UpperLeftCorner.Y + 6, 14,
			r.getWidth() - 360, rgb(190, 205, 225), true);
		tinyFont.left(local ? L"JOGADOR LOCAL" : L"JOGADOR ADVERS\u00c1RIO", ax + 20,
			r.UpperLeftCorner.Y + 22, 14, r.getWidth() - 360, rgb(110, 128, 156));

		// Pequenos chips de estado
		const wchar_t* chipLabels[] = { L"DECK 40", L"EXTRA 15", L"GY 3" };
		s32 chipX = r.LowerRightCorner.X - 330;
		for(const auto* label : chipLabels) {
			const recti chip(chipX, cy - 10, chipX + 66, cy + 10);
			c.roundedBorder(chip, 6, rgb(10, 18, 30), rgb(30, 44, 68));
			tinyFont.center(label, chip, rgb(120, 140, 170));
			chipX += 72;
		}

		tinyFont.right(L"LP", r.LowerRightCorner.X - 160, r.UpperLeftCorner.Y + 5, 14, rgb(110, 128, 156));
		lpFont.right(L"8000", r.LowerRightCorner.X - 20, r.UpperLeftCorner.Y + 14, 30, accent, true);
	}

	void drawBoardSlots(const recti& area) {
		Canvas c{ driver };
		if(area.getHeight() <= 0 || area.getWidth() <= 0)
			return;

		const s32 gap = 8;
		const s32 centerGap = 26;
		const s32 rowH = (area.getHeight() - centerGap - gap * 3) / 4;
		const s32 colW = (area.getWidth() - gap * 4) / 5;
		if(rowH <= 4 || colW <= 4)
			return;

		s32 rowsY[4];
		rowsY[0] = area.UpperLeftCorner.Y;
		rowsY[1] = rowsY[0] + rowH + gap;
		rowsY[2] = rowsY[1] + rowH + centerGap;
		rowsY[3] = rowsY[2] + rowH + gap;

		static const bool OPP_MON[5] = { false, true, false, true, false };
		static const bool OPP_ST[5] = { false, false, true, false, true };
		static const bool YOU_ST[5] = { true, false, false, true, false };
		static const bool YOU_MON[5] = { false, false, true, false, true };

		for(int row = 0; row < 4; ++row) {
			for(int col = 0; col < 5; ++col) {
				const recti slot(area.UpperLeftCorner.X + col * (colW + gap), rowsY[row],
					area.UpperLeftCorner.X + col * (colW + gap) + colW, rowsY[row] + rowH);
				c.rounded(slot, 8, rgb(26, 38, 60));
				recti inner = slot;
				inner.UpperLeftCorner.X += 1;
				inner.UpperLeftCorner.Y += 1;
				inner.LowerRightCorner.X -= 1;
				inner.LowerRightCorner.Y -= 1;
				c.rounded(inner, 7, rgb(11, 18, 32));
				recti recess = slot;
				recess.UpperLeftCorner.X += 6;
				recess.UpperLeftCorner.Y += 6;
				recess.LowerRightCorner.X -= 6;
				recess.LowerRightCorner.Y -= 6;
				if(recess.getWidth() > 4 && recess.getHeight() > 4)
					c.rounded(recess, 5, rgb(9, 15, 27));
				c.line(position2di(slot.UpperLeftCorner.X + 10, slot.UpperLeftCorner.Y + 2),
					position2di(slot.LowerRightCorner.X - 10, slot.UpperLeftCorner.Y + 2),
					SColor(18, 255, 255, 255));

				bool occupied = false;
				if(row == 0)
					occupied = OPP_MON[col];
				else if(row == 1)
					occupied = OPP_ST[col];
				else if(row == 2)
					occupied = YOU_ST[col];
				else
					occupied = YOU_MON[col];
				if(occupied)
					drawMiniCard(slot, row >= 2);
			}
		}

		const s32 centerY = rowsY[1] + rowH + centerGap / 2;
		c.line(position2di(area.UpperLeftCorner.X, centerY),
			position2di(area.LowerRightCorner.X, centerY), rgb(28, 40, 64));

		const wchar_t* phases[] = { L"DP", L"SP", L"M1", L"BP", L"M2", L"FIM" };
		const s32 chipW = 30;
		const s32 chipH = 18;
		const s32 chipGap = 5;
		const s32 total = 6 * chipW + 5 * chipGap;
		s32 cx = area.UpperLeftCorner.X + (area.getWidth() - total) / 2;
		for(int i = 0; i < 6; ++i) {
			const recti chip(cx, centerY - chipH / 2, cx + chipW, centerY + chipH / 2);
			const bool active = (i == 2);
			c.roundedBorder(chip, 7,
				active ? withAlpha(COL_CYAN, 220) : rgb(10, 18, 30),
				active ? COL_CYAN : rgb(30, 44, 68));
			tinyFont.center(phases[i], chip, active ? rgb(3, 18, 26) : rgb(120, 140, 170), active);
			cx += chipW + chipGap;
		}
	}

	void drawMiniCard(const recti& slot, bool local) {
		Canvas c{ driver };
		recti card = slot;
		card.UpperLeftCorner.X += 8;
		card.UpperLeftCorner.Y += 8;
		card.LowerRightCorner.X -= 8;
		card.LowerRightCorner.Y -= 8;
		if(card.getWidth() <= 6 || card.getHeight() <= 6)
			return;

		const SColor accent = local ? COL_CYAN : COL_RUBY;
		c.rounded(recti(card.UpperLeftCorner.X + 1, card.UpperLeftCorner.Y + 3,
					 card.LowerRightCorner.X + 1, card.LowerRightCorner.Y + 3),
			6, SColor(70, 0, 0, 0));
		c.rounded(card, 6, rgb(120, 92, 46));
		recti inner = card;
		inner.UpperLeftCorner.X += 1;
		inner.UpperLeftCorner.Y += 1;
		inner.LowerRightCorner.X -= 1;
		inner.LowerRightCorner.Y -= 1;
		c.roundedGradient(inner, 5, rgb(22, 32, 54), rgb(10, 16, 30));
		c.line(position2di(card.UpperLeftCorner.X + 4, card.UpperLeftCorner.Y + 1),
			position2di(card.LowerRightCorner.X - 4, card.UpperLeftCorner.Y + 1), accent);

		const s32 cx = (card.UpperLeftCorner.X + card.LowerRightCorner.X) / 2;
		const s32 cy = (card.UpperLeftCorner.Y + card.LowerRightCorner.Y) / 2;
		const s32 rad = std::max(4, std::min(card.getWidth(), card.getHeight()) / 6);
		c.diamond(position2di(cx, cy), rad, withAlpha(COL_GOLD, 200));
		c.circle(position2di(cx, cy), std::max(2, rad / 2), rgb(10, 16, 30));
	}

	void drawStatusBar() {
		Canvas c{ driver };
		const recti& r = layout.statusBar;
		const s32 W = r.getWidth();
		c.gradientRect(r, rgb(6, 9, 18), rgb(6, 9, 18), rgb(4, 6, 12), rgb(4, 6, 12));
		c.line(position2di(0, r.UpperLeftCorner.Y), position2di(W, r.UpperLeftCorner.Y), rgb(20, 28, 46));
		smallFont.left(L"Pr\u00e9via visual do novo tema \u2014 EDOPro", 24, r.UpperLeftCorner.Y + 4,
			r.getHeight() - 4, W / 2, COL_TEXT_DIM);
		smallFont.right(L"ESC  Sair   \u2022   v41.0.2", W - 24, r.UpperLeftCorner.Y + 4,
			r.getHeight() - 4, COL_TEXT_DIM);
	}

	void drawToast(u32 now) {
		if(toastText.empty() || now >= toastUntil)
			return;
		Canvas c{ driver };
		const u32 remain = toastUntil - now;
		const f32 fade = remain < 400 ? (f32)remain / 400.0f : 1.0f;
		const s32 tw = (s32)bodyFont.width(toastText.c_str()) + 56;
		const s32 th = 42;
		const s32 cx = layout.header.getWidth() / 2;
		const s32 y = layout.statusBar.UpperLeftCorner.Y - 58;
		const recti r(cx - tw / 2, y, cx + tw / 2, y + th);

		c.rounded(recti(r.UpperLeftCorner.X - 4, r.UpperLeftCorner.Y + 4,
					 r.LowerRightCorner.X + 4, r.LowerRightCorner.Y + 4),
			21, SColor((u32)(80 * fade), 0, 0, 0));
		c.roundedBorder(r, 21, withAlpha(rgb(14, 24, 40), (u32)(245 * fade)),
			withAlpha(COL_CYAN, (u32)(160 * fade)));
		c.circle(position2di(r.UpperLeftCorner.X + 20, r.UpperLeftCorner.Y + 21), 4,
			withAlpha(COL_CYAN, (u32)(255 * fade)));
		bodyFont.left(toastText.c_str(), r.UpperLeftCorner.X + 32, r.UpperLeftCorner.Y,
			r.getHeight(), r.getWidth() - 48,
			withAlpha(rgb(225, 240, 245), (u32)(255 * fade)));
	}

	void drawModal() {
		Canvas c{ driver };
		const auto& screen = driver->getScreenSize();
		c.rect(recti(0, 0, (s32)screen.Width, (s32)screen.Height), SColor(170, 3, 6, 14));
		drawPanel(layout.modalPanel, 18, rgb(20, 28, 48), rgb(12, 18, 32));

		const recti& p = layout.modalPanel;
		const s32 x = p.UpperLeftCorner.X + 26;
		const s32 y = p.UpperLeftCorner.Y + 24;

		c.circle(position2di(x + 22, y + 22), 22, withAlpha(COL_RUBY, 50));
		c.circle(position2di(x + 22, y + 22), 18, rgb(56, 20, 30));
		c.circle(position2di(x + 22, y + 22), 17, rgb(90, 30, 44));
		h2Font.center(L"!", recti(x + 4, y + 4, x + 40, y + 40), rgb(255, 230, 235), true);

		h2Font.left(L"Sair do jogo?", x + 56, y + 2, 32, p.getWidth() - 82, COL_TEXT, true);
		bodyFont.left(L"Tem certeza de que deseja encerrar a sess\u00e3o?", x + 56, y + 36, 24,
			p.getWidth() - 82, COL_TEXT_MUTED);
		smallFont.left(L"Voc\u00ea voltar\u00e1 para a \u00e1rea de trabalho.", x + 56, y + 62, 20,
			p.getWidth() - 82, COL_TEXT_DIM);

		drawModalButton(layout.modalCancel, L"Cancelar", cancelAnim, false);
		drawModalButton(layout.modalExit, L"Sair do jogo", exitAnim, true);
	}

	void drawModalButton(const recti& r, const wchar_t* label, f32 t, bool danger) {
		Canvas c{ driver };
		SColor normalFill, hoverFill, normalBorder, hoverBorder, normalText, hoverText;
		if(danger) {
			normalFill = rgb(92, 24, 40);
			hoverFill = rgb(160, 36, 60);
			normalBorder = rgb(180, 56, 82);
			hoverBorder = COL_RUBY;
			normalText = rgb(255, 220, 228);
			hoverText = rgb(255, 245, 248);
		} else {
			normalFill = rgb(18, 26, 44);
			hoverFill = rgb(27, 39, 66);
			normalBorder = rgb(42, 58, 92);
			hoverBorder = COL_CYAN;
			normalText = rgb(199, 210, 229);
			hoverText = rgb(255, 255, 255);
		}

		if(t > 0.01f) {
			for(int i = 1; i <= 3; ++i) {
				recti g = r;
				g.UpperLeftCorner.X -= i * 2;
				g.UpperLeftCorner.Y -= i * 2;
				g.LowerRightCorner.X += i * 2;
				g.LowerRightCorner.Y += i * 2;
				c.rounded(g, 12 + i * 2,
					withAlpha(danger ? COL_RUBY : COL_CYAN, (u32)(t * (18 - i * 4))));
			}
		}

		const SColor fill = mix(normalFill, hoverFill, t);
		const SColor border = mix(normalBorder, hoverBorder, t);
		const SColor text = mix(normalText, hoverText, t);
		c.rounded(r, 12, border);
		recti inner = r;
		inner.UpperLeftCorner.X += 1;
		inner.UpperLeftCorner.Y += 1;
		inner.LowerRightCorner.X -= 1;
		inner.LowerRightCorner.Y -= 1;
		c.rounded(inner, 11, fill);
		bodyFont.center(label, r, text, true);
	}
};

} // namespace

int main() {
	MockupApp app;
	return app.run();
}
