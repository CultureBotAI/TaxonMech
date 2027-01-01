# Historical review imports, 31 December 2026

The [eligibility ledger](joined-files-20261231.tsv) identifies all 100 October review observations and the earlier September report for each target. The existing [eligibility rule](README.md) gives these observations **zero first reviews**.

All ten pull requests share historical base `9b5a8fff5185b38dc5c77bb35235152c81ea7765`. The incoming target IDs and paths match the rows of [the original inventory](../legacy-review-inventory.tsv). The ledger counts the header as line 1. The inventory, each earlier report and each target record have identical Git blobs at that base and import base `92dfe9ce59df371f4a8025d0752f65c3038da5d6`. Each target SHA-256 describes the taxon record. Each earlier report SHA-256 describes the report itself.

## Path-prefix corrections

The table lists every imported file whose bytes changed. Original hashes cover the files at the pull request heads recorded in the import commit. Present hashes cover the files on this branch. The only substitution is the local account’s home prefix with literal `$HOME`. The repository renderer regenerated all 100 Markdown files from YAML.

| PR | File | Original SHA-256 | Present SHA-256 |
| --- | --- | --- | --- |
| #133 | `reviews/structured/20261019T233615Z-acidianus_sp/review.md` | `b9ffaf34b3d48147849ffcd61c2cd415244d6e435979d6698a7172cf9922b1b4` | `b716a1a5a72c575d33b7d35de525d957f06a1a6aab5975cee33981f7bf698569` |
| #133 | `reviews/structured/20261019T233615Z-acidianus_sp/review.yaml` | `33a8c67f9e0f1f47ed381c3d1d69b6276648d7ecccc0a9928881501bf085dc3b` | `20c6b20ce2c411aa4e2afe52249eda5a2b09dba37bcc43ea37855216b536903f` |
| #134 | `reviews/structured/20261020T033044Z-acidianus_sp_rz1/review.md` | `2cd9f03212e1f686205e80fe4027616257c7b3ae48beb8210eb241f3d3a82bdd` | `9afbe36812a62cc22e5f485e520625bd966137a9e5e4a9e71a18608bb84179b8` |
| #134 | `reviews/structured/20261020T033044Z-acidianus_sp_rz1/review.yaml` | `b6cacb2c63f90962b7b4c895979263ed581369e1ba631785d27c33385ee16b58` | `adc5e98771798e74537b5d68384164ade3d18ca89e3b7870e04433ca2a785aff` |
| #134 | `reviews/structured/20261020T033115Z-acidianus_sulfidivorans/review.md` | `6c536ebac4ed11b53da4ade2ab2cde1e50b4857e9ef70960ce8b72ce80230ec4` | `a24cf17d3014fa42dc4b4fad8e765742ba7a6c1185b205bf8e19204939e4260d` |
| #134 | `reviews/structured/20261020T033115Z-acidianus_sulfidivorans/review.yaml` | `43104ddc62da999a45d2cc8d7541e2e89828fb69d572cf4c4fb98f81146c3d43` | `754bd55d8ed9b10947bcd44a798d5c73bd7158031a7770dc3ad9f1173cd6cf82` |
| #134 | `reviews/structured/20261020T033124Z-acidianus_sulfidivorans_jp7/review.md` | `a922fe2279fae48681e4af169efef4a4e5048fddb9fa244e4f994842cf034712` | `9126847edbea0107861756814fef8e1ff667e721d12358bcb0610df3fd136226` |
| #134 | `reviews/structured/20261020T033124Z-acidianus_sulfidivorans_jp7/review.yaml` | `495cc912e5dbb852c302fb6bdec3be3a03a34b7fa84f8df017cb7b6869b1bcb5` | `4f825c2ea1c5fa86abd369465137de09226c6fb6b6a7224d68caa8a7e962682e` |
| #134 | `reviews/structured/20261020T033134Z-acidianus_tengchongensis/review.md` | `3db501764a74c85434238fa7d61ea6018d0cefd164c2ba2b44ae1083f9a56ff2` | `545a8b9fa8decb0f62a2323c652abe0f2961012aa5971dfeca99ac92d169ed4d` |
| #134 | `reviews/structured/20261020T033134Z-acidianus_tengchongensis/review.yaml` | `257631f3141a713802b315dd42ad03e92d72e3648278993d833d347b806706ec` | `e6e76bc8a91ca2b7a283dd5153be0b88efbc527d30df0b7d0301eb09f3870a6e` |
| #135 | `reviews/structured/20261020T034118Z-acidilobus_aceticus/review.md` | `0e6cc615db23708c8249ec4b1a605822dd9125fba7d995dc2995c5572ef71884` | `5766604a4dba71c005158b9517ddbce8c15da94dfb3a57f5807e87d8a2283cee` |
| #135 | `reviews/structured/20261020T034118Z-acidilobus_aceticus/review.yaml` | `a3803a86434bcf36d6549beb460477b0cdaf8774cc33d7cdc073865fcde6bb9a` | `89f64506b367a3181594f023d94ebc16b5cec205fa72272934ce2461a2ae9b94` |
| #135 | `reviews/structured/20261020T034136Z-acidilobus_saccharovorans/review.md` | `62af6069e1c59a36d245060c32eb223995c7edbd5c6c36e7513a4c1f79f8369c` | `f9bf9ab4a938b77eea69c1f16ccf47ae597cd79c88575fb10474a1e411d0730c` |
| #135 | `reviews/structured/20261020T034136Z-acidilobus_saccharovorans/review.yaml` | `8d837fa185830f3138984b9d76e3983737538d63e2b6679a233d6e29f4af2ccf` | `322cf58b72f8cbe6681ad748097efc54ed2d1aee6c36f355520f7053da794bd0` |
| #135 | `reviews/structured/20261020T034150Z-acidilobus_saccharovorans_345_15/review.md` | `19cfb83fb8a641db8784a4f94a32f96e125094010cd2b6205ee6d1e910cf8150` | `2bde7b0665c5e1e5723d2b4898399cc6d74a56e42c2ab133da2c86eb95f45e2a` |
| #135 | `reviews/structured/20261020T034150Z-acidilobus_saccharovorans_345_15/review.yaml` | `c55cd7729451c8a95060b659dfd41b98933d77922ee65dad9755a758e0c29dd5` | `04ba6b40c3e07d415666fc048bf0d74cdd47b04a958ce83f005e1a2d7ede440a` |
| #135 | `reviews/structured/20261020T034254Z-acidilobus_sp_7a/review.md` | `461a0f57ba5969ee77ce9194e4aae7c71cc58cda4eff539e5fccb8174204c9df` | `a4daa4704d6340892a7637f7ec55a4395b07e271353d453e1903c6c31d3cda6b` |
| #135 | `reviews/structured/20261020T034254Z-acidilobus_sp_7a/review.yaml` | `808e7709da07b0f1731e5f093d6739f4209390e8544eace48da4183585d3729d` | `5e04227d323b2c96aa5d70ccbb3f46e607946be1cfa3384aacecdd3eb3a65431` |
| #137 | `reviews/structured/20261020T035831Z-acidilobus_sulfurireducens/review.md` | `9286e75fa3827aae0861c30bd048ba61f9e56f910219c5eec3134f5d7cdde727` | `cbf8488b965606f2ed1f6bc5bbf52b0a470a666389fe372290ecadaa553903cd` |
| #137 | `reviews/structured/20261020T035831Z-acidilobus_sulfurireducens/review.yaml` | `bc835819b1c16274ff5e23aedd2354a6a83b4b18c05a7049665ae0c0a7ba64b3` | `0ac566bf27e725485dec5fbb87d9a2640129e8ea2e4163f2ed9d06b8b7be3622` |
| #137 | `reviews/structured/20261020T035843Z-acidiplasma_aeolicum/review.md` | `e3f35c164ce5da12fc4c2ff30a201e01361e5f584eae7c7fb3988911e926a7df` | `8f61d8648c2bdf671adae8f1574a0f37cee6357791ae642a6f7f243fba6d32a0` |
| #137 | `reviews/structured/20261020T035843Z-acidiplasma_aeolicum/review.yaml` | `462163a873307057ff46afaf674ada0316039912fa41b678ca122b09ad3f3752` | `0ec54d1dd77507a24196ea3de79e77edd5380c0733068f91747e8deaa9292740` |
| #137 | `reviews/structured/20261020T035855Z-acidiplasma_cupricumulans/review.md` | `0b3ccd43766537c10021f0e9b2a5298fc9f193aef4ea2d2c1e1ad3ef547c7f60` | `ad452814294912a1e3a7e8fdf3cc17069ee9a7a96e6faa92de6383005ef5ca1e` |
| #137 | `reviews/structured/20261020T035855Z-acidiplasma_cupricumulans/review.yaml` | `ab678d29ddaa5434a9f86417e6645989ff9eea38474935195526d68021731007` | `d1d9fbb1016c6d2386e4bbc9df11a1c83476488d63956d949501b87861f039e5` |
| #137 | `reviews/structured/20261020T035907Z-acidiplasma_cupricumulans_jcm_13668_dsm_16651/review.md` | `b5414a00963f5f5f9a8e9ccb4efcdb4d8fc465cd3663ebb6d38926aac15b0d4b` | `8b2591ea6a530f2b2d8bc178eb87006cceb7b4e01802ec8e0c8f3c61fe176331` |
| #137 | `reviews/structured/20261020T035907Z-acidiplasma_cupricumulans_jcm_13668_dsm_16651/review.yaml` | `445266ddbffbc186ef9f8c5f1d83bb8c5b9b7bbe055066350bcbcb419d95ba0e` | `5cf84ff1c496e5420302413b25368457c8796ff6f70ed3b88f6186c33077d9cf` |
