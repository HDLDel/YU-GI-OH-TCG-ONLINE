# nlohmann/json (vendorizado)

Header-only `nlohmann/json` versão **3.11.3**, integrado para o build não depender
de pacote externo no sistema.

- Site: https://github.com/nlohmann/json
- Arquivo usado: `single_include/nlohmann/json.hpp` (release v3.11.3)
- Licença: MIT (veja `LICENSE.MIT`)

O `meson.build` procura primeiro `dependency('nlohmann_json')`. Se o pacote do
sistema não existir, usa automaticamente este diretório.
