# V36 HUD rendering optimization

Cache the last connection color in the HUD element dataset rather than comparing CSSOM normalized rgb() to a hex string every frame. This avoids repeated style assignments during stable network quality. Verified original and modified ZIP CRC, central directory offsets, one write across 100 identical updates and three writes across two quality transitions. No real browser, full server startup or iPhone benchmark performed. Test branch only; no account or DB changes.
