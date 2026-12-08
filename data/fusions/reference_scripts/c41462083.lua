-- Gerado por tools/generate_fusion_scripts.py a partir de classic_recipes.json.
-- Receita fusion-006: Dragão Milenar
-- Materiais: Mago do Tempo, Bebê Dragão
-- Magia de referência: Polimerização (24094653)
--
-- ATENÇÃO: este é um script de REFERÊNCIA para um monstro de fusão sem efeito.
-- Não sobrescreva o script oficial de CardScripts sem revisar os efeitos da carta.
local s,id=GetID()
function s.initial_effect(c)
    c:EnableReviveLimit()
    Fusion.AddProcMix(c,true,true,71625222,88819587)
end
