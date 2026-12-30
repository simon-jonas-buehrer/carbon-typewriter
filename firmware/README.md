# Carbon firmware

[Flash and learn](../docs/05-commission.md) · [Enable output after testing](../docs/06-service.md) · [Studio guide](../docs/07-studio.md)

Run commands here in `firmware/`. The ESP32-C3 hosts Studio from flash. The same [interface](page.html) and [print planner](studio.js) generate the public preview. Images stay in the browser.

## Build

Install the [Arduino core and CLI](../docs/05-commission.md) first. Use the script so the keyboard and page are generated before compilation.

```sh
sh program.sh build
```

Default output goes to `build/capture/`. A local `Learn/Local.h` selects a separate build directory. Keep that file private to the machine. Never connect machine plugs during USB programming.

## Test without a typewriter

Run `sh test.sh` with Python 3, uv, a C++17 compiler and the Arduino tools installed. It simulates the matrix, checks interrupted jobs and compiles both configurations without uploading.

The [image planner](art.js) samples the browser font to choose marks. [GitHub Actions](../.github/workflows/pages.yml) publishes a standalone preview.
