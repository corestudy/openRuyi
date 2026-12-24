# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: corestudy <xianglun.ruyi@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global pty_version 1.2.0-beta.12
%global pty_protocol 9
%global opencode_dir %{_libdir}/opencode

# Node loads these private add-ons by absolute path.
%global __provides_exclude_from ^%{opencode_dir}/.*[.]node$
%global __requires_exclude ^(pty|watcher)[.]node.*$

Name:           opencode
Version:        2.6.7
Release:        %autorelease
Summary:        Interactive coding agent for the terminal
License:        MIT AND Apache-2.0 AND ISC AND BSD-2-Clause AND BSD-3-Clause AND BlueOak-1.0.0 AND CC-BY-3.0 AND CC0-1.0 AND 0BSD
URL:            https://opencode.ai/
VCS:            git:https://github.com/anomalyco/opencode.git
#!RemoteAsset:  sha256:0f77d5d2b259c8149bc89bbb5ef4d18cc659f336c64bca553aa8f103f2ef1f1c
Source0:        https://github.com/anomalyco/opencode/archive/refs/tags/v%{version}.tar.gz#/opencode-%{version}.tar.gz
# The platform packages from @lydell use the corresponding node-pty sources.
#!RemoteAsset:  sha256:45a012e37699bb70c9050cbf2e06e71b0b842de4cda58e938e3de973f6d5a36a
Source1:        https://registry.npmjs.org/node-pty/-/node-pty-%{pty_version}.tgz
# Reconstruct the workspace without running npm lifecycle scripts.
Source2:        prepare-node.mjs
# Map the consumed bun.lock entries to local archives and license scopes.
Source3:        modules.tsv
# These registry sources are also checked against the upstream lockfile.
#!RemoteAsset:  sha256:5c553670cf41d82e70539f67bdd7499272a126c3c866aa241e32a0dde3de30ae
Source4:        https://registry.npmjs.org/abbrev/-/abbrev-4.0.0.tgz#/npm-abbrev-4.0.0.tgz
#!RemoteAsset:  sha256:8badca0adc02b89807c7f9a530c2cd50b40baab14ade7af53b704f198aabe11e
Source5:        https://registry.npmjs.org/acorn/-/acorn-8.16.0.tgz#/npm-acorn-8.16.0.tgz
#!RemoteAsset:  sha256:7dd4a61668a9a4e8d4e903f1a254f94d53dafd3f316f2b9b597c5ad8c79cb57e
Source6:        https://registry.npmjs.org/agent-base/-/agent-base-7.1.4.tgz#/npm-agent-base-7.1.4.tgz
#!RemoteAsset:  sha256:18ab2cc908992e76626ec90f97d9f543429ea24e80a26edd8ddb30d15d73c86a
Source7:        https://registry.npmjs.org/@agentclientprotocol/sdk/-/sdk-1.6.0.tgz#/npm-agentclientprotocol-sdk-1.6.0.tgz
#!RemoteAsset:  sha256:3e7a2bc874fc6cd6c64bba1c79e8dd1173e71b4f01378a5adc256d64dd1b6d9c
Source8:        https://registry.npmjs.org/@ai-sdk/provider/-/provider-3.0.19.tgz#/npm-ai-sdk-provider-3.0.19.tgz
#!RemoteAsset:  sha256:a370c58847035217626014ac6fce094a1420fdf0d033a68c2cf8fab77e1c6789
Source9:        https://registry.npmjs.org/ansi-regex/-/ansi-regex-6.3.0.tgz#/npm-ansi-regex-6.3.0.tgz
#!RemoteAsset:  sha256:cf1a540e3f6fea66004a28785587ca84d12f9886f9c025453b109330651aaf3f
Source10:       https://registry.npmjs.org/@anthropic-ai/sdk/-/sdk-0.71.2.tgz#/npm-anthropic-ai-sdk-0.71.2.tgz
#!RemoteAsset:  sha256:ed68c3f0af61d392546cae651a34469124aa1f446e405e5e7009668ae41d547d
Source11:       https://registry.npmjs.org/@aws-crypto/crc32/-/crc32-5.2.0.tgz#/npm-aws-crypto-crc32-5.2.0.tgz
#!RemoteAsset:  sha256:42aa9abd7adb5928b922e009433f46df0613a57f18bace8dbfb43cd1d0f772d3
Source12:       https://registry.npmjs.org/@aws-crypto/util/-/util-5.2.0.tgz#/npm-aws-crypto-util-5.2.0.tgz
#!RemoteAsset:  sha256:9ad184d7f16e463ca79668bdb5b16be0c421c1d1a289f6d6c5a26f39658cb667
Source13:       https://registry.npmjs.org/@aws/lambda-invoke-store/-/lambda-invoke-store-0.3.0.tgz#/npm-aws-lambda-invoke-store-0.3.0.tgz
#!RemoteAsset:  sha256:2aae3abc875669a32cf6dc12ef50d16355dd01d63a375fa01e87d18d8ccc509a
Source14:       https://registry.npmjs.org/@aws-sdk/core/-/core-3.977.8.tgz#/npm-aws-sdk-core-3.977.8.tgz
#!RemoteAsset:  sha256:54e5ef83d658560a466477e0643b6766b37cb94a20e40fc0c068f5f18cb3c252
Source15:       https://registry.npmjs.org/@aws-sdk/credential-provider-cognito-identity/-/credential-provider-cognito-identity-3.972.68.tgz#/npm-aws-sdk-credential-provider-cognito-identity-3.972.68.tgz
#!RemoteAsset:  sha256:5bcbf3ee9d17751c6a8422b5780ca9faac1677324b49b0608e6ef8ac8296f087
Source16:       https://registry.npmjs.org/@aws-sdk/credential-provider-env/-/credential-provider-env-3.972.69.tgz#/npm-aws-sdk-credential-provider-env-3.972.69.tgz
#!RemoteAsset:  sha256:d04f43bd1de088651aa9348ac6fb1913b43052b44d2bb966fbd0b4021f75cea1
Source17:       https://registry.npmjs.org/@aws-sdk/credential-provider-http/-/credential-provider-http-3.972.71.tgz#/npm-aws-sdk-credential-provider-http-3.972.71.tgz
#!RemoteAsset:  sha256:9b8f09447187caa52aa79ff153c4eb1ba275b477d02bbd70fdb7b2dc5eafe60a
Source18:       https://registry.npmjs.org/@aws-sdk/credential-provider-ini/-/credential-provider-ini-3.973.14.tgz#/npm-aws-sdk-credential-provider-ini-3.973.14.tgz
#!RemoteAsset:  sha256:696f9b9f98292182f89dc86f1f9289c68438ab486c62cd08f1abf9888c6aeff7
Source19:       https://registry.npmjs.org/@aws-sdk/credential-provider-login/-/credential-provider-login-3.972.76.tgz#/npm-aws-sdk-credential-provider-login-3.972.76.tgz
#!RemoteAsset:  sha256:e5bf3fa9a58206c19757ec7b8db3bc3cd6f04fd7df40cf168e732c6d7565a979
Source20:       https://registry.npmjs.org/@aws-sdk/credential-provider-node/-/credential-provider-node-3.972.80.tgz#/npm-aws-sdk-credential-provider-node-3.972.80.tgz
#!RemoteAsset:  sha256:ade4dbc5ea0d6a29ac2be592b9aff35b633b44e8df184a23449fc650d760e9d0
Source21:       https://registry.npmjs.org/@aws-sdk/credential-provider-process/-/credential-provider-process-3.972.69.tgz#/npm-aws-sdk-credential-provider-process-3.972.69.tgz
#!RemoteAsset:  sha256:ddd9e8fdecc0f45f231a60541933658fa57eea302e4f674f930c4ae25b76a6e3
Source22:       https://registry.npmjs.org/@aws-sdk/credential-provider-sso/-/credential-provider-sso-3.973.13.tgz#/npm-aws-sdk-credential-provider-sso-3.973.13.tgz
#!RemoteAsset:  sha256:77f229f00196d58abbc79fe9da1f1c3d1a101f2bd799d5fd9772fa00e45e9a65
Source23:       https://registry.npmjs.org/@aws-sdk/credential-provider-web-identity/-/credential-provider-web-identity-3.972.75.tgz#/npm-aws-sdk-credential-provider-web-identity-3.972.75.tgz
#!RemoteAsset:  sha256:c1513614180ecfb5e5e54fdff8d7dd354677892d5e0a30e42ca72fe255fe73cb
Source24:       https://registry.npmjs.org/@aws-sdk/credential-providers/-/credential-providers-3.1057.0.tgz#/npm-aws-sdk-credential-providers-3.1057.0.tgz
#!RemoteAsset:  sha256:0e685b7a410d970a331c67bd144735b5c1a1e14756c213a9ada6f3c08de33cb3
Source25:       https://registry.npmjs.org/@aws-sdk/nested-clients/-/nested-clients-3.997.43.tgz#/npm-aws-sdk-nested-clients-3.997.43.tgz
#!RemoteAsset:  sha256:47ace2652d1c303cebc68db0f59705471c8107edf82f3483cb1ab1a26b53ac76
Source26:       https://registry.npmjs.org/@aws-sdk/signature-v4-multi-region/-/signature-v4-multi-region-3.996.45.tgz#/npm-aws-sdk-signature-v4-multi-region-3.996.45.tgz
#!RemoteAsset:  sha256:acc11c96c7a23e8d8b2d5fe9401b9661ddf8846c06f6d055785d8dc01e425381
Source27:       https://registry.npmjs.org/@aws-sdk/token-providers/-/token-providers-3.1111.0.tgz#/npm-aws-sdk-token-providers-3.1111.0.tgz
#!RemoteAsset:  sha256:83738def7499a852a646620a9673aa6389d81b0ffaae6edf312d3572ae7a3416
Source28:       https://registry.npmjs.org/@aws-sdk/xml-builder/-/xml-builder-3.972.39.tgz#/npm-aws-sdk-xml-builder-3.972.39.tgz
#!RemoteAsset:  sha256:35d828a52d5f1f18fa069632ce6bb47f797aeac22c543a813511d0afc73dadff
Source29:       https://registry.npmjs.org/aws4fetch/-/aws4fetch-1.0.20.tgz#/npm-aws4fetch-1.0.20.tgz
#!RemoteAsset:  sha256:fa8b176fa0b5d1d72b41ad33443f1f4f75933157a45010dffb51719f40c19c67
Source30:       https://registry.npmjs.org/@babel/code-frame/-/code-frame-7.29.7.tgz#/npm-babel-code-frame-7.29.7.tgz
#!RemoteAsset:  sha256:0cf63b5ed704654bdc7574be035883b2eb3f8872c795a6b8dbb690cb7a3d54b9
Source31:       https://registry.npmjs.org/@babel/compat-data/-/compat-data-7.29.7.tgz#/npm-babel-compat-data-7.29.7.tgz
#!RemoteAsset:  sha256:46dd458b3d2bc29daa0e9e01f13b399ab544a8013f27ac6c51b56b831c8a0ed3
Source32:       https://registry.npmjs.org/@babel/core/-/core-7.29.7.tgz#/npm-babel-core-7.29.7.tgz
#!RemoteAsset:  sha256:b5ced4fd7c23a580549182676c43c03a8731b9625e66270f443ab27cd21b502d
Source33:       https://registry.npmjs.org/@babel/generator/-/generator-7.29.8.tgz#/npm-babel-generator-7.29.8.tgz
#!RemoteAsset:  sha256:9c495b23b4c9f6b917a1363765eccd42a96c022e19a4f8bf3dc6620e19cdeeba
Source34:       https://registry.npmjs.org/@babel/helper-annotate-as-pure/-/helper-annotate-as-pure-7.29.7.tgz#/npm-babel-helper-annotate-as-pure-7.29.7.tgz
#!RemoteAsset:  sha256:5b5446f3d32b10ba38cb308af5f65e76afcddaacd7b817e71055a6de6ab934e0
Source35:       https://registry.npmjs.org/@babel/helper-compilation-targets/-/helper-compilation-targets-7.29.7.tgz#/npm-babel-helper-compilation-targets-7.29.7.tgz
#!RemoteAsset:  sha256:4732b4b71afda975aae01a8821bc5b77488254b162b87b527e3018548132e5ea
Source36:       https://registry.npmjs.org/@babel/helper-create-class-features-plugin/-/helper-create-class-features-plugin-7.29.7.tgz#/npm-babel-helper-create-class-features-plugin-7.29.7.tgz
#!RemoteAsset:  sha256:94fb962c489aae2c4e5581f1494721083dc76dddd7c703314dd4d7ff965d2a3f
Source37:       https://registry.npmjs.org/@babel/helper-globals/-/helper-globals-7.29.7.tgz#/npm-babel-helper-globals-7.29.7.tgz
#!RemoteAsset:  sha256:19e4760889b4d8b3d55d2db83bfedc057ebea1839c13837386a7f0acf94a21e5
Source38:       https://registry.npmjs.org/@babel/helper-member-expression-to-functions/-/helper-member-expression-to-functions-7.29.7.tgz#/npm-babel-helper-member-expression-to-functions-7.29.7.tgz
#!RemoteAsset:  sha256:9b450e94445d86395e12d74981be606bb90d4e92e99ae358093d1318d78c6568
Source39:       https://registry.npmjs.org/@babel/helper-module-imports/-/helper-module-imports-7.18.6.tgz#/npm-babel-helper-module-imports-7.18.6.tgz
#!RemoteAsset:  sha256:4bdf46cf597b875ce16770f151159ca34f96c20ba3c112dc8d7f6c6d6cce770c
Source40:       https://registry.npmjs.org/@babel/helper-module-imports/-/helper-module-imports-7.29.7.tgz#/npm-babel-helper-module-imports-7.29.7.tgz
#!RemoteAsset:  sha256:dbb3b9b10b0a2828f5af58a6317685b1a150464c6bd54995069c526aba45e6e4
Source41:       https://registry.npmjs.org/@babel/helper-module-transforms/-/helper-module-transforms-7.29.7.tgz#/npm-babel-helper-module-transforms-7.29.7.tgz
#!RemoteAsset:  sha256:5fbcc1984e70178ddf399ed38d0a9c8e15061d083a7edaf947361b8922db49f5
Source42:       https://registry.npmjs.org/@babel/helper-optimise-call-expression/-/helper-optimise-call-expression-7.29.7.tgz#/npm-babel-helper-optimise-call-expression-7.29.7.tgz
#!RemoteAsset:  sha256:00824ca9e3a146e73a071849b085668ae2012b7fff58056442ab9d33d1e357e8
Source43:       https://registry.npmjs.org/@babel/helper-plugin-utils/-/helper-plugin-utils-7.29.7.tgz#/npm-babel-helper-plugin-utils-7.29.7.tgz
#!RemoteAsset:  sha256:cd070ae564316796df48ff2476ce0448b87dd9d682a17197e60b706ebee5f1aa
Source44:       https://registry.npmjs.org/@babel/helper-replace-supers/-/helper-replace-supers-7.29.7.tgz#/npm-babel-helper-replace-supers-7.29.7.tgz
#!RemoteAsset:  sha256:3371575d536fc8d30fffb98a158ad17d626abd1ab897b7f48992ddf72eec79dd
Source45:       https://registry.npmjs.org/@babel/helper-skip-transparent-expression-wrappers/-/helper-skip-transparent-expression-wrappers-7.29.7.tgz#/npm-babel-helper-skip-transparent-expression-wrappers-7.29.7.tgz
#!RemoteAsset:  sha256:124565ecd300d7187973060ba6b1d1c4f296e55f0489ddfd6af794f516fed127
Source46:       https://registry.npmjs.org/@babel/helper-string-parser/-/helper-string-parser-7.29.7.tgz#/npm-babel-helper-string-parser-7.29.7.tgz
#!RemoteAsset:  sha256:7a31904bc45f1bb232d5e5dd797d12296f4a27fb4bf0f6d517827700f997dc1f
Source47:       https://registry.npmjs.org/@babel/helper-validator-identifier/-/helper-validator-identifier-7.29.7.tgz#/npm-babel-helper-validator-identifier-7.29.7.tgz
#!RemoteAsset:  sha256:e32d8ff2cc0455c5210f92f0844d2cb6e1d61b83ee17d7b328fe410f9021e4cd
Source48:       https://registry.npmjs.org/@babel/helper-validator-option/-/helper-validator-option-7.29.7.tgz#/npm-babel-helper-validator-option-7.29.7.tgz
#!RemoteAsset:  sha256:20f1459b23066ba65d0dec68ee59ff5e2284c72fe22f98a7153a6cccef903c80
Source49:       https://registry.npmjs.org/@babel/parser/-/parser-7.29.8.tgz#/npm-babel-parser-7.29.8.tgz
#!RemoteAsset:  sha256:057657073b46cc6c9dc0f4e44d092f9572ac4c89eca10e49149e0f564b133ec9
Source50:       https://registry.npmjs.org/babel-plugin-jsx-dom-expressions/-/babel-plugin-jsx-dom-expressions-0.40.10.tgz#/npm-babel-plugin-jsx-dom-expressions-0.40.10.tgz
#!RemoteAsset:  sha256:83b73bda742f06422c53deda112d3d8c5f4a6f207a2ca220fd2f4d1b2e5e39f4
Source51:       https://registry.npmjs.org/@babel/plugin-syntax-jsx/-/plugin-syntax-jsx-7.29.7.tgz#/npm-babel-plugin-syntax-jsx-7.29.7.tgz
#!RemoteAsset:  sha256:f5c774297c3a21e54c941c8407830d3c328c3741f96448aa424053efc40e230f
Source52:       https://registry.npmjs.org/@babel/plugin-syntax-typescript/-/plugin-syntax-typescript-7.29.7.tgz#/npm-babel-plugin-syntax-typescript-7.29.7.tgz
#!RemoteAsset:  sha256:caaac4fe7cf2b3f66a6c8ae5c1dba89b9ac61bfc15134b68ab951e16f8398919
Source53:       https://registry.npmjs.org/@babel/plugin-transform-modules-commonjs/-/plugin-transform-modules-commonjs-7.29.7.tgz#/npm-babel-plugin-transform-modules-commonjs-7.29.7.tgz
#!RemoteAsset:  sha256:e06f4e06719a6ed1068b0f915389ee20c8206e171eed556f1bbdaf145d6cf079
Source54:       https://registry.npmjs.org/@babel/plugin-transform-typescript/-/plugin-transform-typescript-7.29.7.tgz#/npm-babel-plugin-transform-typescript-7.29.7.tgz
#!RemoteAsset:  sha256:981dff58574ce0856a9f7afba1eeb7b3eabe66999902568f956f0c3545171c39
Source55:       https://registry.npmjs.org/babel-preset-solid/-/babel-preset-solid-1.9.15.tgz#/npm-babel-preset-solid-1.9.15.tgz
#!RemoteAsset:  sha256:936ed7d4193e5720a72ab427e50e81ea6fabbbc99d1cb2b1b5a4770a84690c70
Source56:       https://registry.npmjs.org/@babel/preset-typescript/-/preset-typescript-7.27.1.tgz#/npm-babel-preset-typescript-7.27.1.tgz
#!RemoteAsset:  sha256:5e0ee28d5536e986cf5ff2da0f096fb84810d9136c2a64c6c78a6b495a0e7764
Source57:       https://registry.npmjs.org/@babel/template/-/template-7.29.7.tgz#/npm-babel-template-7.29.7.tgz
#!RemoteAsset:  sha256:cf16861f356fd766361ba4d85d5462b6320e0e59f05cb55c762d8f5dff83e234
Source58:       https://registry.npmjs.org/@babel/traverse/-/traverse-7.29.8.tgz#/npm-babel-traverse-7.29.8.tgz
#!RemoteAsset:  sha256:514a4ed09355fe1417f03e89c5a5f518745e2eb75a4069d25b55a3e7298069de
Source59:       https://registry.npmjs.org/@babel/types/-/types-7.29.8.tgz#/npm-babel-types-7.29.8.tgz
#!RemoteAsset:  sha256:9025508d9125eee531bbc49ce3ae560183975ad595f058c378bd56af4152fb16
Source60:       https://registry.npmjs.org/balanced-match/-/balanced-match-4.0.4.tgz#/npm-balanced-match-4.0.4.tgz
#!RemoteAsset:  sha256:b1b7a945b52685269083425216d6597e33d97bf21699d656e92fdb3eb5210a85
Source61:       https://registry.npmjs.org/base64-js/-/base64-js-1.5.1.tgz#/npm-base64-js-1.5.1.tgz
#!RemoteAsset:  sha256:3b5542bccffe56386f8139a5091369a1917fab3398241d8a37aff57c7d4d0040
Source62:       https://registry.npmjs.org/baseline-browser-mapping/-/baseline-browser-mapping-2.11.15.tgz#/npm-baseline-browser-mapping-2.11.15.tgz
#!RemoteAsset:  sha256:f5a943ea290e66f64cb9adaaed2ff1b7c4ee02a4cca9d709d9c9c6c222512e82
Source63:       https://registry.npmjs.org/bignumber.js/-/bignumber.js-9.3.1.tgz#/npm-bignumber.js-9.3.1.tgz
#!RemoteAsset:  sha256:c32834c3d3621c8db5f0b50b5240e733b3ab4a5938cb414a729ae58c827ae66d
Source64:       https://registry.npmjs.org/bin-links/-/bin-links-6.0.2.tgz#/npm-bin-links-6.0.2.tgz
#!RemoteAsset:  sha256:9701a257a1e25b0caf9740a48979d4d955e61c0e4dfa7508d4a789eb4e41caa0
Source65:       https://registry.npmjs.org/bowser/-/bowser-2.14.1.tgz#/npm-bowser-2.14.1.tgz
#!RemoteAsset:  sha256:ef8448ec78f20b692f04fa6d01f39b5ab34c66404bea3429f5a39c6c9e0be8b4
Source66:       https://registry.npmjs.org/brace-expansion/-/brace-expansion-5.0.12.tgz#/npm-brace-expansion-5.0.12.tgz
#!RemoteAsset:  sha256:1cd18e862c8640b4568b1425a7df4ee030ff201d45b2da8f9f222d2987494ffc
Source67:       https://registry.npmjs.org/braces/-/braces-3.0.3.tgz#/npm-braces-3.0.3.tgz
#!RemoteAsset:  sha256:6cbf6cf3bcb0f8d436b0f8347a2b6c606e765f7705f859aa39d1e444300f884f
Source68:       https://registry.npmjs.org/browserslist/-/browserslist-4.28.8.tgz#/npm-browserslist-4.28.8.tgz
#!RemoteAsset:  sha256:8f455159e342103e7854ed6a4cc73edbab144d857917c88edefea862f09fe75a
Source69:       https://registry.npmjs.org/buffer-equal-constant-time/-/buffer-equal-constant-time-1.0.1.tgz#/npm-buffer-equal-constant-time-1.0.1.tgz
#!RemoteAsset:  sha256:35e49d4240c91cbe4ca29926139feea848302e9eea317f31d9e81b972ce90911
Source70:       https://registry.npmjs.org/bundle-name/-/bundle-name-4.1.0.tgz#/npm-bundle-name-4.1.0.tgz
#!RemoteAsset:  sha256:da249af06a7c66ae62dc1fd676cf3ca8b802c894e681ee53906c03ba9d1aeda7
Source71:       https://registry.npmjs.org/cacache/-/cacache-20.0.4.tgz#/npm-cacache-20.0.4.tgz
#!RemoteAsset:  sha256:31aa93f13ffd7fef90b767b1b33f92dc251b4578f17764a44a72ba759528364d
Source72:       https://registry.npmjs.org/caniuse-lite/-/caniuse-lite-1.0.30001809.tgz#/npm-caniuse-lite-1.0.30001809.tgz
#!RemoteAsset:  sha256:90dc91404af2f0354fc8af1e6195eddc3df4a216b94aed7da602226b4cda591f
Source73:       https://registry.npmjs.org/ci-info/-/ci-info-4.4.0.tgz#/npm-ci-info-4.4.0.tgz
#!RemoteAsset:  sha256:b9cd8157d231c221049ad640668281c04212c4491cc9c6ce4cf42b9783ab05d7
Source74:       https://registry.npmjs.org/@clack/core/-/core-1.0.0-alpha.1.tgz#/npm-clack-core-1.0.0-alpha.1.tgz
#!RemoteAsset:  sha256:3628bdf1358e9af13ac6565b0801467ffd9dcccb8d55db4885e35c078b9d2028
Source75:       https://registry.npmjs.org/@clack/prompts/-/prompts-1.0.0-alpha.1.tgz#/npm-clack-prompts-1.0.0-alpha.1.tgz
#!RemoteAsset:  sha256:da971248204343b147d77395a34a5a0d0804e07c2325cc8b5085867de40aa79a
Source76:       https://registry.npmjs.org/cluster-key-slot/-/cluster-key-slot-1.1.2.tgz#/npm-cluster-key-slot-1.1.2.tgz
#!RemoteAsset:  sha256:4ce9f5ab6f0b5d360af270e0483063ec92329a1bf9970efc45a2c02f49d16f70
Source77:       https://registry.npmjs.org/cmd-shim/-/cmd-shim-8.0.0.tgz#/npm-cmd-shim-8.0.0.tgz
#!RemoteAsset:  sha256:7daee313a9d473eb69fd1ed25ae31cd60165e4bfbc7cf87a9a3ee1c7ee36d719
Source78:       https://registry.npmjs.org/common-ancestor-path/-/common-ancestor-path-2.0.0.tgz#/npm-common-ancestor-path-2.0.0.tgz
#!RemoteAsset:  sha256:0410553aef3843250cad63603c4d808217ac1ed9f16381879b8617696f64c101
Source79:       https://registry.npmjs.org/cross-spawn/-/cross-spawn-7.1.2.tgz#/npm-cross-spawn-7.1.2.tgz
#!RemoteAsset:  sha256:31a59523b764560845e79191632d9967d6f83514cc4c97394b0810287c101743
Source80:       https://registry.npmjs.org/cssesc/-/cssesc-3.0.0.tgz#/npm-cssesc-3.0.0.tgz
#!RemoteAsset:  sha256:a5742b1b775d0b29fb562ff7e12f7ca19874e1c47322087b47a79230791642a1
Source81:       https://registry.npmjs.org/data-uri-to-buffer/-/data-uri-to-buffer-4.0.1.tgz#/npm-data-uri-to-buffer-4.0.1.tgz
#!RemoteAsset:  sha256:89c1ac9c946ee8905a875837114528e97eeae35e03be3190584b2216af43e4a7
Source82:       https://registry.npmjs.org/debug/-/debug-4.4.3.tgz#/npm-debug-4.4.3.tgz
#!RemoteAsset:  sha256:221997185065b746a870ddd6f1ed85aaeeaf666183ee927d0ab9a6fe29f1be26
Source83:       https://registry.npmjs.org/default-browser/-/default-browser-5.5.1.tgz#/npm-default-browser-5.5.1.tgz
#!RemoteAsset:  sha256:3c94fbe0d90b610de6dc068180c780cbb7ef0ade6d2f3a7b5401f99f215d7429
Source84:       https://registry.npmjs.org/default-browser-id/-/default-browser-id-5.0.1.tgz#/npm-default-browser-id-5.0.1.tgz
#!RemoteAsset:  sha256:bbe9fe67a229c64ff9b8c77ace12278e2d44048a2a5af96e5fc95abbc94c49b5
Source85:       https://registry.npmjs.org/define-lazy-prop/-/define-lazy-prop-3.0.0.tgz#/npm-define-lazy-prop-3.0.0.tgz
#!RemoteAsset:  sha256:ef51327ad58243cf533326219f5ebaa5029280bd0fafcc11f7c23156639593d6
Source86:       https://registry.npmjs.org/diff/-/diff-8.0.4.tgz#/npm-diff-8.0.4.tgz
#!RemoteAsset:  sha256:e34511f144fc6b34ce536bd60fb1ed27dd965f07a7c317407e79dd6be9e8f399
Source87:       https://registry.npmjs.org/dom-serializer/-/dom-serializer-2.0.0.tgz#/npm-dom-serializer-2.0.0.tgz
#!RemoteAsset:  sha256:c67164b4a994eaeaecbd968c2e5e5415407ae6fb4486bbb470594154e25feb45
Source88:       https://registry.npmjs.org/domelementtype/-/domelementtype-2.3.0.tgz#/npm-domelementtype-2.3.0.tgz
#!RemoteAsset:  sha256:f3952abb7e2635d8e942822d68cfb1fdaba61148d17a1a5692bdd163d6ca4784
Source89:       https://registry.npmjs.org/domhandler/-/domhandler-5.0.3.tgz#/npm-domhandler-5.0.3.tgz
#!RemoteAsset:  sha256:272918a13e7e093ddc983666954164e098fb2443f06f476f34bf47005e12c140
Source90:       https://registry.npmjs.org/domutils/-/domutils-3.2.2.tgz#/npm-domutils-3.2.2.tgz
#!RemoteAsset:  sha256:8e5ed315949cab608db54d342406c9925443d657ba3fa494b177f5d1c98ce344
Source91:       https://registry.npmjs.org/drizzle-orm/-/drizzle-orm-1.0.0-rc.5-169397b.tgz#/npm-drizzle-orm-1.0.0-rc.5-169397b.tgz
#!RemoteAsset:  sha256:487cb94dff2414772c3bb648a5e4e41c03cbbcc64263d08a56e36d735fc848fe
Source92:       https://registry.npmjs.org/ecdsa-sig-formatter/-/ecdsa-sig-formatter-1.0.11.tgz#/npm-ecdsa-sig-formatter-1.0.11.tgz
#!RemoteAsset:  sha256:41705a35c964192dfc742863f0e099727ccda7ff2bd67a06d09b093a336f2b0e
Source93:       https://registry.npmjs.org/effect/-/effect-4.1.0.tgz#/npm-effect-4.1.0.tgz
#!RemoteAsset:  sha256:4efa6a158261f0ca1c5d7181e08a5c1600c71af26c7db8614ee7b3cefc7f5b93
Source94:       https://registry.npmjs.org/@effect/platform-node/-/platform-node-4.1.0.tgz#/npm-effect-platform-node-4.1.0.tgz
#!RemoteAsset:  sha256:87c08358e8baecf32df5c04ef279e71b279c618214f656083ca7ede1eaedf08f
Source95:       https://registry.npmjs.org/@effect/platform-node-shared/-/platform-node-shared-4.1.0.tgz#/npm-effect-platform-node-shared-4.1.0.tgz
#!RemoteAsset:  sha256:7f36320c846da79fc93e730ce715d1a345c658713c6f24db438204c49c7a621b
Source96:       https://registry.npmjs.org/@effect/sql-sqlite-node/-/sql-sqlite-node-4.1.0.tgz#/npm-effect-sql-sqlite-node-4.1.0.tgz
#!RemoteAsset:  sha256:51fbbb13e90bbc5f8902c771dde115514150fdfac8edb0066d6a113b5f2ea549
Source97:       https://registry.npmjs.org/electron-to-chromium/-/electron-to-chromium-1.5.411.tgz#/npm-electron-to-chromium-1.5.411.tgz
#!RemoteAsset:  sha256:9f40e54c0586f30882ece0ee0d22654394b89321e89cb55e8faf12ed8ccff981
Source98:       https://registry.npmjs.org/emoji-regex/-/emoji-regex-10.6.0.tgz#/npm-emoji-regex-10.6.0.tgz
#!RemoteAsset:  sha256:6b0c60f7351a0b65bb1fc8dbb9299f09e7ecf6d89103d0651bf369e6f463a632
Source99:       https://registry.npmjs.org/entities/-/entities-4.5.0.tgz#/npm-entities-4.5.0.tgz
#!RemoteAsset:  sha256:a4de957ab0852f6c91eae59a6000ced5a25a04f0b6e1c3062fbad732a6b5479d
Source100:      https://registry.npmjs.org/entities/-/entities-6.0.1.tgz#/npm-entities-6.0.1.tgz
#!RemoteAsset:  sha256:554b7e2a79fa9eda0439714011fa42d77c6829842faa91e022070015bfd483a0
Source101:      https://registry.npmjs.org/entities/-/entities-7.0.1.tgz#/npm-entities-7.0.1.tgz
#!RemoteAsset:  sha256:e045f94c235c7adc50e77ba2a579c7bec41b496b6b47c3a7845f7c1e19959a88
Source102:      https://registry.npmjs.org/esbuild/-/esbuild-0.28.2.tgz#/npm-esbuild-0.28.2.tgz
#!RemoteAsset:  sha256:7c62d4bb196e59b39c5af79e550d6fe4261649a74d9f5e605b071e1da6081c92
Source103:      https://registry.npmjs.org/eventsource/-/eventsource-3.0.7.tgz#/npm-eventsource-3.0.7.tgz
#!RemoteAsset:  sha256:44a0a0ca6cecea76ac47de3e73414ceb32dbbfb8f3b6408906d81170c68e36ed
Source104:      https://registry.npmjs.org/eventsource-parser/-/eventsource-parser-3.1.1.tgz#/npm-eventsource-parser-3.1.1.tgz
#!RemoteAsset:  sha256:1d91d0b0faa50cba223fa937c7b5a4a662968b1d78b3e59dca5c917dd5cf72b2
Source105:      https://registry.npmjs.org/extend/-/extend-3.0.2.tgz#/npm-extend-3.0.2.tgz
#!RemoteAsset:  sha256:1b7c9a6b7c7a3d812460eaee0561d0b367ece710fcdc8a2b1e3c078ee8ed6a25
Source106:      https://registry.npmjs.org/extend-shallow/-/extend-shallow-2.0.1.tgz#/npm-extend-shallow-2.0.1.tgz
#!RemoteAsset:  sha256:4abf0d58a4977fce2240e08c280a2bc59f5363e9553a4f236cea6d74cce40c52
Source107:      https://registry.npmjs.org/fetch-blob/-/fetch-blob-3.2.0.tgz#/npm-fetch-blob-3.2.0.tgz
#!RemoteAsset:  sha256:1a6c3a3446cb1d693cf6b62785e2f6d8f9596305aff474dd2b31b2d8d427593c
Source108:      https://registry.npmjs.org/fill-range/-/fill-range-7.1.1.tgz#/npm-fill-range-7.1.1.tgz
#!RemoteAsset:  sha256:1ff73b4138ea33f0fd0f41b67910409a2c8eb1b71a4cf1a4f8ab738a6e8487e9
Source109:      https://registry.npmjs.org/formdata-polyfill/-/formdata-polyfill-4.0.10.tgz#/npm-formdata-polyfill-4.0.10.tgz
#!RemoteAsset:  sha256:413d98ddd5b14e4ad826be254208e3b376acdcb9cafb72b397dc26dc59406a58
Source110:      https://registry.npmjs.org/fs-minipass/-/fs-minipass-3.0.3.tgz#/npm-fs-minipass-3.0.3.tgz
#!RemoteAsset:  sha256:f4eac31aca79e91ccf70587820d98a144ce138213848924e19e87e8f4be964ab
Source111:      https://registry.npmjs.org/fuzzysort/-/fuzzysort-3.1.0.tgz#/npm-fuzzysort-3.1.0.tgz
#!RemoteAsset:  sha256:bcef4048202c052a07338626509ee89fdd94cb8c972fddb1c27c41f3929f7eee
Source112:      https://registry.npmjs.org/@gar/promise-retry/-/promise-retry-1.0.3.tgz#/npm-gar-promise-retry-1.0.3.tgz
#!RemoteAsset:  sha256:439c4c3b435011c92f9c725bd461e2253a4e0c6d780f1b7057a45f591c69999c
Source113:      https://registry.npmjs.org/gaxios/-/gaxios-7.3.1.tgz#/npm-gaxios-7.3.1.tgz
#!RemoteAsset:  sha256:f9c3f2c868755c074152ecd291733c56c536678b0284c34c3613365bc730db94
Source114:      https://registry.npmjs.org/gcp-metadata/-/gcp-metadata-8.1.2.tgz#/npm-gcp-metadata-8.1.2.tgz
#!RemoteAsset:  sha256:df9f92ef26a35d4f92cb8a73415dfea8dadaf294a03e60e4d176df82f38d17c9
Source115:      https://registry.npmjs.org/gensync/-/gensync-1.0.0-beta.2.tgz#/npm-gensync-1.0.0-beta.2.tgz
#!RemoteAsset:  sha256:4451f58e2f5a4ef27ae8b4ba25b64be97d3a8413dc8614a4321a10d418eee6d7
Source116:      https://registry.npmjs.org/get-east-asian-width/-/get-east-asian-width-1.6.0.tgz#/npm-get-east-asian-width-1.6.0.tgz
#!RemoteAsset:  sha256:55c1e833cde18c3e0415c5bd148a09531a061777e3ecc5384ea9ee8e6b73e0a9
Source117:      https://registry.npmjs.org/gitlab-ai-provider/-/gitlab-ai-provider-6.25.1.tgz#/npm-gitlab-ai-provider-6.25.1.tgz
#!RemoteAsset:  sha256:afdbb686c86592fd659d73277c6bb7ccc01f368a3e5e9367e54356a3deef0610
Source118:      https://registry.npmjs.org/glob/-/glob-13.0.5.tgz#/npm-glob-13.0.5.tgz
#!RemoteAsset:  sha256:499530b85428ea27785a8ea1772458d6b821d2c917cbc1ae8f8843dca9b5327a
Source119:      https://registry.npmjs.org/google-auth-library/-/google-auth-library-10.9.1.tgz#/npm-google-auth-library-10.9.1.tgz
#!RemoteAsset:  sha256:3a921c0d4e333f94be726fc2c0ce10025f8d87f8fae5affa01a52b2da7970bbd
Source120:      https://registry.npmjs.org/google-logging-utils/-/google-logging-utils-1.1.3.tgz#/npm-google-logging-utils-1.1.3.tgz
#!RemoteAsset:  sha256:00ee183c70daba928e16ca2e76f97fc63e8a4bb1cb727ad14d428bf9657fa4ea
Source121:      https://registry.npmjs.org/google-logging-utils/-/google-logging-utils-1.2.0.tgz#/npm-google-logging-utils-1.2.0.tgz
#!RemoteAsset:  sha256:3961374aa161e6fed80d6f4b6aaf2fb7eafd2c9e5be34e865b375f0114dd099c
Source122:      https://registry.npmjs.org/graceful-fs/-/graceful-fs-4.2.11.tgz#/npm-graceful-fs-4.2.11.tgz
#!RemoteAsset:  sha256:2328a45656a86412b7418f59cb64b95eeedb4f287350ad7680bb8a30a981fbbf
Source123:      https://registry.npmjs.org/gray-matter/-/gray-matter-4.0.3.tgz#/npm-gray-matter-4.0.3.tgz
#!RemoteAsset:  sha256:b5ba1cfa593f6262c482c2cb34d5703a9f187b29aaaaf1dc045503ebdaceb673
Source124:      https://registry.npmjs.org/hosted-git-info/-/hosted-git-info-9.0.3.tgz#/npm-hosted-git-info-9.0.3.tgz
#!RemoteAsset:  sha256:1a8edaa7f53f58c6f7899acb68e3b7fa361e8f9ba5dfeaaaa3d0522064f07a48
Source125:      https://registry.npmjs.org/html-entities/-/html-entities-2.3.3.tgz#/npm-html-entities-2.3.3.tgz
#!RemoteAsset:  sha256:7913fb842d292726d2b1b1fdd0ca8fb86be41c63efe06a15064c728353274966
Source126:      https://registry.npmjs.org/htmlparser2/-/htmlparser2-8.0.2.tgz#/npm-htmlparser2-8.0.2.tgz
#!RemoteAsset:  sha256:d75e1e6a11587954da5e2f0e2b5c4b397a16d28cc2f7bdf64e9027fc2fe593ee
Source127:      https://registry.npmjs.org/http-cache-semantics/-/http-cache-semantics-4.3.0.tgz#/npm-http-cache-semantics-4.3.0.tgz
#!RemoteAsset:  sha256:785f73faa92bfba8d61da20bf59325ab2b3dca1bbc0bbac523406f404d8a6f02
Source128:      https://registry.npmjs.org/http-proxy-agent/-/http-proxy-agent-7.0.2.tgz#/npm-http-proxy-agent-7.0.2.tgz
#!RemoteAsset:  sha256:960f89e8e5240882f64249d04a538421dd39d62ffacc138544647cc3251bc0e0
Source129:      https://registry.npmjs.org/https-proxy-agent/-/https-proxy-agent-7.0.6.tgz#/npm-https-proxy-agent-7.0.6.tgz
#!RemoteAsset:  sha256:40789b7733e230a0439e07075fe2f37819f4a47ee7115fe17188451fab8e3941
Source130:      https://registry.npmjs.org/iconv-lite/-/iconv-lite-0.7.3.tgz#/npm-iconv-lite-0.7.3.tgz
#!RemoteAsset:  sha256:678343c15f08b67d61a04606ec651fc6c7dd48bffe6b3c9b3bd9077aaa16f0ab
Source131:      https://registry.npmjs.org/ignore-walk/-/ignore-walk-8.0.0.tgz#/npm-ignore-walk-8.0.0.tgz
#!RemoteAsset:  sha256:5919489fd4fd1b2fa1064a06e561fb02d0baa3f265770286c710fc9c4aa60955
Source132:      https://registry.npmjs.org/immer/-/immer-11.1.4.tgz#/npm-immer-11.1.4.tgz
#!RemoteAsset:  sha256:c197ef8c5b8306af6416977532ccc71cb1f389e608b8976ccabf58a63041d831
Source133:      https://registry.npmjs.org/ini/-/ini-6.0.0.tgz#/npm-ini-6.0.0.tgz
#!RemoteAsset:  sha256:f9e1d0dd369c002f43770c6ee35942c8078e76d080a1e18e89113eef865f26ff
Source134:      https://registry.npmjs.org/ip-address/-/ip-address-10.7.4.tgz#/npm-ip-address-10.7.4.tgz
#!RemoteAsset:  sha256:1a230b0b25c81eff06bdee3856a742fd17260169b0bf958de9368c4b3ce2ddee
Source135:      https://registry.npmjs.org/is-docker/-/is-docker-3.0.0.tgz#/npm-is-docker-3.0.0.tgz
#!RemoteAsset:  sha256:eb342b3dbc0586b3b0fecbb75f1758ee70f8c340c3f54ca5e0306d06030fc989
Source136:      https://registry.npmjs.org/is-extendable/-/is-extendable-0.1.1.tgz#/npm-is-extendable-0.1.1.tgz
#!RemoteAsset:  sha256:8c5d4286146ad62fc1096981700ce1c22a167708926fca01f9ca74f9bb50bc19
Source137:      https://registry.npmjs.org/is-extglob/-/is-extglob-2.1.1.tgz#/npm-is-extglob-2.1.1.tgz
#!RemoteAsset:  sha256:3fe453fb193bb58f6f0505dfb1151230935380b5b55e1f9864261c2aafc1bec6
Source138:      https://registry.npmjs.org/is-glob/-/is-glob-4.0.3.tgz#/npm-is-glob-4.0.3.tgz
#!RemoteAsset:  sha256:cd159ae41854fe8d71bd408f2d9786de0033feda519f084ccd176d5ac605d954
Source139:      https://registry.npmjs.org/is-in-ssh/-/is-in-ssh-1.0.0.tgz#/npm-is-in-ssh-1.0.0.tgz
#!RemoteAsset:  sha256:dbde95b8434fc4757624974d4139c4f32391d08c4153565ae91a5f3fd772e07b
Source140:      https://registry.npmjs.org/is-inside-container/-/is-inside-container-1.0.0.tgz#/npm-is-inside-container-1.0.0.tgz
#!RemoteAsset:  sha256:7b75c1057198cf97696909a9bee176c9c5e9bcb5b03bf3ecef2f484defadd51e
Source141:      https://registry.npmjs.org/is-number/-/is-number-7.0.0.tgz#/npm-is-number-7.0.0.tgz
#!RemoteAsset:  sha256:f0f93f9796c2e768a487a35bbe8f96c0b703edeb01add088686ba91a72b92eb2
Source142:      https://registry.npmjs.org/is-wsl/-/is-wsl-3.1.1.tgz#/npm-is-wsl-3.1.1.tgz
#!RemoteAsset:  sha256:9e4a01fded18c5588601d7e32bd70d4438956054dea3b02ea459bdcf169d05bf
Source143:      https://registry.npmjs.org/@isaacs/string-locale-compare/-/string-locale-compare-1.1.0.tgz#/npm-isaacs-string-locale-compare-1.1.0.tgz
#!RemoteAsset:  sha256:47cfe872e088e28c53b736fef305324b57cc1cfc9f72a9b0f769f92731cb8359
Source144:      https://registry.npmjs.org/isexe/-/isexe-2.0.0.tgz#/npm-isexe-2.0.0.tgz
#!RemoteAsset:  sha256:c33d5be3c3ae9b9932eb3192f00f754673341b0fd427be653834192620bb28a2
Source145:      https://registry.npmjs.org/isexe/-/isexe-4.0.0.tgz#/npm-isexe-4.0.0.tgz
#!RemoteAsset:  sha256:54aa7cd16f1490ee74eb8eefd31557669e8af8113e564717be249ad23afba1fa
Source146:      https://registry.npmjs.org/isomorphic-ws/-/isomorphic-ws-5.0.0.tgz#/npm-isomorphic-ws-5.0.0.tgz
#!RemoteAsset:  sha256:37f66a1f637c04fd17d8ce2fa7615dc123805dc890e20df53010ccaab049c99b
Source147:      https://registry.npmjs.org/jose/-/jose-6.0.11.tgz#/npm-jose-6.0.11.tgz
#!RemoteAsset:  sha256:2c725162048cfd9b215d2578995b7cc24e847777b9f810068d75cd4b8484e7e1
Source148:      https://registry.npmjs.org/jose/-/jose-6.2.9.tgz#/npm-jose-6.2.9.tgz
#!RemoteAsset:  sha256:bc16f658c1f6d63e0c8738ab881d03f49f1955d8f853cdcb8f7d315cf62f0082
Source149:      https://registry.npmjs.org/@jridgewell/gen-mapping/-/gen-mapping-0.3.13.tgz#/npm-jridgewell-gen-mapping-0.3.13.tgz
#!RemoteAsset:  sha256:db52f9f62558baab13353dd39e3200750fc33e6a129a575b46226f493776e230
Source150:      https://registry.npmjs.org/@jridgewell/resolve-uri/-/resolve-uri-3.1.2.tgz#/npm-jridgewell-resolve-uri-3.1.2.tgz
#!RemoteAsset:  sha256:47ad3b0d20a2e5e31ed65049829440fb1e3d4ac554d93f8040562c1821816585
Source151:      https://registry.npmjs.org/@jridgewell/sourcemap-codec/-/sourcemap-codec-1.5.5.tgz#/npm-jridgewell-sourcemap-codec-1.5.5.tgz
#!RemoteAsset:  sha256:c64c71a119630d5abe8246889edf334b2ca9ddad094e20d623332956b1453ccf
Source152:      https://registry.npmjs.org/@jridgewell/trace-mapping/-/trace-mapping-0.3.31.tgz#/npm-jridgewell-trace-mapping-0.3.31.tgz
#!RemoteAsset:  sha256:d884c7a2d8adb5568c1272d92b4f9c62707f4226cf9e7b22e7b957c7361e3c53
Source153:      https://registry.npmjs.org/js-tokens/-/js-tokens-4.0.0.tgz#/npm-js-tokens-4.0.0.tgz
#!RemoteAsset:  sha256:7f005cf0b8ee639b4557e0e321dc067c1f2aa0a442d096e03f2ab53353738794
Source154:      https://registry.npmjs.org/js-yaml/-/js-yaml-3.15.2.tgz#/npm-js-yaml-3.15.2.tgz
#!RemoteAsset:  sha256:0c712225ccca9a70bf83f2ac2f52a268c858c7df3b3df196f1623239d80d3c09
Source155:      https://registry.npmjs.org/jsesc/-/jsesc-3.1.0.tgz#/npm-jsesc-3.1.0.tgz
#!RemoteAsset:  sha256:4c4f502953cfb36cfe1c6c4989676bf9b76899a253237fc0220814b88ff903b6
Source156:      https://registry.npmjs.org/json-bigint/-/json-bigint-1.0.0.tgz#/npm-json-bigint-1.0.0.tgz
#!RemoteAsset:  sha256:cc964d2560f141a81d417c2bb9328c6981942edcceb81b11c9c749529e82e687
Source157:      https://registry.npmjs.org/json-parse-even-better-errors/-/json-parse-even-better-errors-5.0.0.tgz#/npm-json-parse-even-better-errors-5.0.0.tgz
#!RemoteAsset:  sha256:f226eeeb376ac32a3b299e307dbadc7060099e7a0eb9916fa09dcf565fe828c1
Source158:      https://registry.npmjs.org/json-stringify-nice/-/json-stringify-nice-1.1.4.tgz#/npm-json-stringify-nice-1.1.4.tgz
#!RemoteAsset:  sha256:4a0315b8671e7463bae7af7c142cdf19e9aa7ba39eb36dc2df383b8648e3cbc9
Source159:      https://registry.npmjs.org/jsonc-parser/-/jsonc-parser-3.3.1.tgz#/npm-jsonc-parser-3.3.1.tgz
#!RemoteAsset:  sha256:cf6c2edd3a8f77080beabb6c46b51e5853b61422341a0ef2e05a9e83a90bffce
Source160:      https://registry.npmjs.org/jsonparse/-/jsonparse-1.3.1.tgz#/npm-jsonparse-1.3.1.tgz
#!RemoteAsset:  sha256:fe8c17bdefd71811a6b1e8944a2b2f09dbf3bcbe74ec1d124584a546025fa352
Source161:      https://registry.npmjs.org/just-diff/-/just-diff-6.0.2.tgz#/npm-just-diff-6.0.2.tgz
#!RemoteAsset:  sha256:7c74270468e01a08c11d676f4f82b9951b8da72726d2f006ee3453e8118c2b1f
Source162:      https://registry.npmjs.org/just-diff-apply/-/just-diff-apply-5.5.0.tgz#/npm-just-diff-apply-5.5.0.tgz
#!RemoteAsset:  sha256:c8bc0cf9fbbdc9d2f1b6f3f97ab9c1f70130eec6b153f29fd69baa5a6aa8341d
Source163:      https://registry.npmjs.org/jwa/-/jwa-2.0.1.tgz#/npm-jwa-2.0.1.tgz
#!RemoteAsset:  sha256:ed3a5fb027f8ce1006c8e30a37e88e7cd49824d4873efca8765304b20fe92e12
Source164:      https://registry.npmjs.org/jws/-/jws-4.0.1.tgz#/npm-jws-4.0.1.tgz
#!RemoteAsset:  sha256:6c24443b5b6ca52d3dce399c1e2c27c4591c7529765513eeaa0c265b0c0e63da
Source165:      https://registry.npmjs.org/kind-of/-/kind-of-6.0.3.tgz#/npm-kind-of-6.0.3.tgz
#!RemoteAsset:  sha256:e46c8eaafc64f168603aebd39cfd0e987bec39a93ade280653e2331fd2516a22
Source166:      https://registry.npmjs.org/lru-cache/-/lru-cache-11.5.2.tgz#/npm-lru-cache-11.5.2.tgz
#!RemoteAsset:  sha256:b11e78819544a6606e3317647a5593c102ea38d3c5afae62cd63f9c2c369485a
Source167:      https://registry.npmjs.org/lru-cache/-/lru-cache-5.1.1.tgz#/npm-lru-cache-5.1.1.tgz
#!RemoteAsset:  sha256:ea63ec1826750e2ee63713ac476350e413116d836613a2f8b18b31899accd9dd
Source168:      https://registry.npmjs.org/make-fetch-happen/-/make-fetch-happen-15.0.6.tgz#/npm-make-fetch-happen-15.0.6.tgz
#!RemoteAsset:  sha256:c78d05f20aff3bc95f024b19e53f72998cfc5f69c42b126c49dff8b1b271bc46
Source169:      https://registry.npmjs.org/micromatch/-/micromatch-4.0.8.tgz#/npm-micromatch-4.0.8.tgz
#!RemoteAsset:  sha256:2b21054e65d0eabd58c5002d2713e968dd47b15700bfed4b7281a344ded1c420
Source170:      https://registry.npmjs.org/mime-db/-/mime-db-1.54.0.tgz#/npm-mime-db-1.54.0.tgz
#!RemoteAsset:  sha256:2f9dd28353c303ff8750fbf68e474755b01c54a989883d227d605f7bfa3dd2ac
Source171:      https://registry.npmjs.org/mime-types/-/mime-types-3.0.2.tgz#/npm-mime-types-3.0.2.tgz
#!RemoteAsset:  sha256:a6cea46915bfc6c3fae60f9bd003ea4f9d6a4233aa59a9ca729474d3824ca9e5
Source172:      https://registry.npmjs.org/minimatch/-/minimatch-10.2.5.tgz#/npm-minimatch-10.2.5.tgz
#!RemoteAsset:  sha256:7ad2907443a21947802c8e4fcbb7ecd6f1b66f3d0a83908235d93a2174cf9e5d
Source173:      https://registry.npmjs.org/minipass/-/minipass-3.3.6.tgz#/npm-minipass-3.3.6.tgz
#!RemoteAsset:  sha256:52ac61be743755e3fdc98e560086d0d4a1e2c7fd3643387792db38e322d27d12
Source174:      https://registry.npmjs.org/minipass/-/minipass-7.1.3.tgz#/npm-minipass-7.1.3.tgz
#!RemoteAsset:  sha256:1a4d094d890b9fa542e1608a73bef29e90389fa8960e40441c5d25284d7c4097
Source175:      https://registry.npmjs.org/minipass-collect/-/minipass-collect-2.0.1.tgz#/npm-minipass-collect-2.0.1.tgz
#!RemoteAsset:  sha256:098d4ea2b587d9ca3c27caa288f15f5f10266c1f6a62047a4f5399ac1496d34b
Source176:      https://registry.npmjs.org/minipass-fetch/-/minipass-fetch-5.0.2.tgz#/npm-minipass-fetch-5.0.2.tgz
#!RemoteAsset:  sha256:26baadb82d20dc010e4c9037491d2f1483705adc7e484abe1dc5486e41cab33b
Source177:      https://registry.npmjs.org/minipass-flush/-/minipass-flush-1.0.7.tgz#/npm-minipass-flush-1.0.7.tgz
#!RemoteAsset:  sha256:0b64f23832fd6391b879182615c6d0363371b0df2fa37a7d63e30903b156078f
Source178:      https://registry.npmjs.org/minipass-pipeline/-/minipass-pipeline-1.2.4.tgz#/npm-minipass-pipeline-1.2.4.tgz
#!RemoteAsset:  sha256:5b4c9e1b1a7db12cb43e8e320a4bb8b40b23cbb6ed0f52dd67494d2375906d06
Source179:      https://registry.npmjs.org/minipass-sized/-/minipass-sized-2.0.0.tgz#/npm-minipass-sized-2.0.0.tgz
#!RemoteAsset:  sha256:99bf2e29618172dd71f0654737490c68f71bc7e2379d473e38f9fef2dbece2e3
Source180:      https://registry.npmjs.org/minizlib/-/minizlib-3.1.0.tgz#/npm-minizlib-3.1.0.tgz
#!RemoteAsset:  sha256:55c36d1e1ee68f34b614f6f75cc1f5d9a3c6506faa0ab1ced833745244170de7
Source181:      https://registry.npmjs.org/@modelcontextprotocol/client/-/client-2.4.0.tgz#/npm-modelcontextprotocol-client-2.4.0.tgz
#!RemoteAsset:  sha256:e0c1eb59e43eeb6c9912e8f4dbd0c473976cdd4dda21f9473958d2bd15e3a98c
Source182:      https://registry.npmjs.org/@modelcontextprotocol/core/-/core-2.4.0.tgz#/npm-modelcontextprotocol-core-2.4.0.tgz
#!RemoteAsset:  sha256:5fe197468cda6f6b1244408b7a418d263e4b2c936add391a0094dcb10e5e49f7
Source183:      https://registry.npmjs.org/@modelcontextprotocol/server/-/server-2.4.0.tgz#/npm-modelcontextprotocol-server-2.4.0.tgz
#!RemoteAsset:  sha256:f6616e15e530ed552f9daa2d3ce71963947c6bc7c98c9b64fd3e673fd02622c6
Source184:      https://registry.npmjs.org/ms/-/ms-2.1.3.tgz#/npm-ms-2.1.3.tgz
#!RemoteAsset:  sha256:b5a2dfee1dc0ac52c623cd5c0304be5a8a41cfad40e09f1a13606972cb2dbc04
Source185:      https://registry.npmjs.org/negotiator/-/negotiator-1.0.0.tgz#/npm-negotiator-1.0.0.tgz
#!RemoteAsset:  sha256:b10455d15a977c0cd17a1cb0eb679e03d939f8ef8d4302eb33e1f78dacc71f82
Source186:      https://registry.npmjs.org/node-addon-api/-/node-addon-api-7.1.1.tgz#/npm-node-addon-api-7.1.1.tgz
#!RemoteAsset:  sha256:eba234134890897807b85c2bc67cd32d0242eb9be1d1c62513797fdaab60c971
Source187:      https://registry.npmjs.org/node-domexception/-/node-domexception-1.0.0.tgz#/npm-node-domexception-1.0.0.tgz
#!RemoteAsset:  sha256:615af90e363f8f276b4b54f8e6c163cf3686dce1d8867dd7e52cbed4d38d2dab
Source188:      https://registry.npmjs.org/node-fetch/-/node-fetch-3.3.2.tgz#/npm-node-fetch-3.3.2.tgz
#!RemoteAsset:  sha256:725122ff2b5634d447dfad1635312f16b737bdf6c1726165b4ce0336a20ed89a
Source189:      https://registry.npmjs.org/node-releases/-/node-releases-2.0.53.tgz#/npm-node-releases-2.0.53.tgz
#!RemoteAsset:  sha256:0f9914e5614ba8c750d221c44b2b04e9300ebf32a3e800925ffdf7070cc28b24
Source190:      https://registry.npmjs.org/nopt/-/nopt-9.0.0.tgz#/npm-nopt-9.0.0.tgz
#!RemoteAsset:  sha256:4f48b02bc8135961804c3810aa25e4a7a22799187bcc50599393948623960671
Source191:      https://registry.npmjs.org/npm-bundled/-/npm-bundled-5.0.0.tgz#/npm-npm-bundled-5.0.0.tgz
#!RemoteAsset:  sha256:e84e3ad4f61ad06bf5ede7165ead233c3b0679acb6885d5a879190a04e216862
Source192:      https://registry.npmjs.org/npm-install-checks/-/npm-install-checks-8.0.0.tgz#/npm-npm-install-checks-8.0.0.tgz
#!RemoteAsset:  sha256:6d4a7fccd54a01f80aee0f24f6f7851b38cad7c7f9478e5c7e5858c37bab0e64
Source193:      https://registry.npmjs.org/npm-normalize-package-bin/-/npm-normalize-package-bin-5.0.0.tgz#/npm-npm-normalize-package-bin-5.0.0.tgz
#!RemoteAsset:  sha256:e44b831a8457c34eda51e6d3a51e459c3e0c03cdcf06eb3e77d911a1be3afdec
Source194:      https://registry.npmjs.org/npm-package-arg/-/npm-package-arg-13.0.2.tgz#/npm-npm-package-arg-13.0.2.tgz
#!RemoteAsset:  sha256:dddf0658640a410ceaefb07c18e3a807d7d071a1dd0d1ab894749279c0a54285
Source195:      https://registry.npmjs.org/npm-packlist/-/npm-packlist-10.0.4.tgz#/npm-npm-packlist-10.0.4.tgz
#!RemoteAsset:  sha256:602b0c72fa0e11396961c2259c24760bf4ca055d6d63b4e5fcda0a89eab96eb5
Source196:      https://registry.npmjs.org/npm-pick-manifest/-/npm-pick-manifest-11.0.3.tgz#/npm-npm-pick-manifest-11.0.3.tgz
#!RemoteAsset:  sha256:8425c064fcdf3165cbef24689b7f54307f4fee71cb1635de289a85281581a6fe
Source197:      https://registry.npmjs.org/npm-registry-fetch/-/npm-registry-fetch-19.1.1.tgz#/npm-npm-registry-fetch-19.1.1.tgz
#!RemoteAsset:  sha256:88dcd3e47fbb0ab7b9160014531c0e99a7ab478656d465a7985c25c759701b9a
Source198:      https://registry.npmjs.org/@npmcli/agent/-/agent-4.0.2.tgz#/npm-npmcli-agent-4.0.2.tgz
#!RemoteAsset:  sha256:3d94e4232ea48b06e5b562884d2870948a7a04763dbed95e4d3a6612594c50e1
Source199:      https://registry.npmjs.org/@npmcli/arborist/-/arborist-9.4.0.tgz#/npm-npmcli-arborist-9.4.0.tgz
#!RemoteAsset:  sha256:a798919cb220d40fbfa8dd69edfd5bc168f7733bc3340f05175de8cd24340b65
Source200:      https://registry.npmjs.org/@npmcli/config/-/config-10.8.1.tgz#/npm-npmcli-config-10.8.1.tgz
#!RemoteAsset:  sha256:a96ef9d8e12634c74d2e7d98a62fa81b8d20e362529c3b4722e4f7854233d62c
Source201:      https://registry.npmjs.org/@npmcli/fs/-/fs-5.0.0.tgz#/npm-npmcli-fs-5.0.0.tgz
#!RemoteAsset:  sha256:eab38abdbcf74d62a2268e1740a42af717d80700f4ac911077a6b55a92532f99
Source202:      https://registry.npmjs.org/@npmcli/git/-/git-7.0.2.tgz#/npm-npmcli-git-7.0.2.tgz
#!RemoteAsset:  sha256:07fe8f932ecbf1212badc2a8e6cf43816cdbd0a90f0f78b38b1af3423524e40e
Source203:      https://registry.npmjs.org/@npmcli/installed-package-contents/-/installed-package-contents-4.0.0.tgz#/npm-npmcli-installed-package-contents-4.0.0.tgz
#!RemoteAsset:  sha256:3def0befde17e5f038930d86a52da68e282ae35316282025923000a631d0b0d5
Source204:      https://registry.npmjs.org/@npmcli/map-workspaces/-/map-workspaces-5.0.3.tgz#/npm-npmcli-map-workspaces-5.0.3.tgz
#!RemoteAsset:  sha256:898ee842204ffc9137e5963c8367e7c627d486c4d5bad22bfec203dd0dfeb307
Source205:      https://registry.npmjs.org/@npmcli/metavuln-calculator/-/metavuln-calculator-9.0.3.tgz#/npm-npmcli-metavuln-calculator-9.0.3.tgz
#!RemoteAsset:  sha256:38ebecb8bc0f99269b9cea8977caf518c143547ba9d01891fd81e0a9c5a8c392
Source206:      https://registry.npmjs.org/@npmcli/name-from-folder/-/name-from-folder-4.0.0.tgz#/npm-npmcli-name-from-folder-4.0.0.tgz
#!RemoteAsset:  sha256:bab9d1b0ced5ff209b97cff493fa36602195de8158cafd5cc87e07ca8bc9f407
Source207:      https://registry.npmjs.org/@npmcli/node-gyp/-/node-gyp-5.0.0.tgz#/npm-npmcli-node-gyp-5.0.0.tgz
#!RemoteAsset:  sha256:8ede25c8ffbc475664b64c75e8f97fa3137f40d55f1ce308b543f441afbcaebf
Source208:      https://registry.npmjs.org/@npmcli/package-json/-/package-json-7.0.5.tgz#/npm-npmcli-package-json-7.0.5.tgz
#!RemoteAsset:  sha256:fbf64a6c5cf24f97acab84d5ea706b574baf832805bde705831f2e020e46830c
Source209:      https://registry.npmjs.org/@npmcli/promise-spawn/-/promise-spawn-9.0.1.tgz#/npm-npmcli-promise-spawn-9.0.1.tgz
#!RemoteAsset:  sha256:c310ff8f4b97f535243fe0cbad759de365bf26be6750e4614f6bfd5d1ba4cb4e
Source210:      https://registry.npmjs.org/@npmcli/query/-/query-5.0.0.tgz#/npm-npmcli-query-5.0.0.tgz
#!RemoteAsset:  sha256:1462724c359bbdcd745fd1fdaf030d1b27ceb26b86af481168803c0ae77a7aba
Source211:      https://registry.npmjs.org/@npmcli/redact/-/redact-4.0.0.tgz#/npm-npmcli-redact-4.0.0.tgz
#!RemoteAsset:  sha256:e39fb95c6b0783d7fd25950bd11adc61f49f6f3e4a206e91a5aa61317561c539
Source212:      https://registry.npmjs.org/@npmcli/run-script/-/run-script-10.0.4.tgz#/npm-npmcli-run-script-10.0.4.tgz
#!RemoteAsset:  sha256:4558b9347d5d71703793be81fe2b46d8fa0e4c79aa927dc246d5a44a4a64801c
Source213:      https://registry.npmjs.org/open/-/open-11.0.4.tgz#/npm-open-11.0.4.tgz
#!RemoteAsset:  sha256:e48de0f4c5dbecebdeb864233f5ea49be07cd3e0ff3bd3e1e6745dc5e168cced
Source214:      https://registry.npmjs.org/openai/-/openai-6.49.0.tgz#/npm-openai-6.49.0.tgz
#!RemoteAsset:  sha256:11e2afae4775acd23e73cf4a131a395d2198eae3bddded177220fbdab9673cd2
Source215:      https://registry.npmjs.org/@opentelemetry/api/-/api-1.9.1.tgz#/npm-opentelemetry-api-1.9.1.tgz
#!RemoteAsset:  sha256:839f98360bc0279984f97facb41d0a24d6b61ea7f7d7ac18c9e7aa9e984ae34f
Source216:      https://registry.npmjs.org/@opentui/core/-/core-0.9.18.tgz#/npm-opentui-core-0.9.18.tgz
#!RemoteAsset:  sha256:76bbd42679c38ca78c125b651e382ded791712896fb3ec64dba17c9746033c24
Source217:      https://registry.npmjs.org/@opentui/keymap/-/keymap-0.9.18.tgz#/npm-opentui-keymap-0.9.18.tgz
#!RemoteAsset:  sha256:945b4b5e82f2b61593ff6e641ee3e90489afac8e00a947825660518f364fb02d
Source218:      https://registry.npmjs.org/@opentui/solid/-/solid-0.9.18.tgz#/npm-opentui-solid-0.9.18.tgz
#!RemoteAsset:  sha256:3ab7ca464e7ae0fe5603b0acf6f8f5f722fb83c55c3de35973b27f55f0078cfc
Source219:      https://registry.npmjs.org/@opentunnel/client/-/client-0.6.2.tgz#/npm-opentunnel-client-0.6.2.tgz
#!RemoteAsset:  sha256:a086114f428cb5a28c79d9be0c8a4b2c1186a607d526b221f8774492581d06ef
Source220:      https://registry.npmjs.org/@opentunnel/protocol/-/protocol-0.6.2.tgz#/npm-opentunnel-protocol-0.6.2.tgz
#!RemoteAsset:  sha256:b52ce5684950a7e5792d67c2bec28125695c55c1d689a778ee6c64efdb15b5f0
Source221:      https://registry.npmjs.org/p-map/-/p-map-7.0.6.tgz#/npm-p-map-7.0.6.tgz
#!RemoteAsset:  sha256:d671739e5e4b8d1f1042fe3f337c0b471b01a9abd7bb9afb764305d919118612
Source222:      https://registry.npmjs.org/pacote/-/pacote-21.5.1.tgz#/npm-pacote-21.5.1.tgz
#!RemoteAsset:  sha256:bf7a6b5577a287153c9a6bf7be953556b998f2a57706eb7a5371ec7eb0088d41
Source223:      https://registry.npmjs.org/@parcel/watcher/-/watcher-2.5.1.tgz#/npm-parcel-watcher-2.5.1.tgz
#!RemoteAsset:  sha256:7812054b8ae7617b2703bd0a99fea188d6fa19c2ab558a856b598445d334aa5f
Source224:      https://registry.npmjs.org/parse-conflict-json/-/parse-conflict-json-5.0.1.tgz#/npm-parse-conflict-json-5.0.1.tgz
#!RemoteAsset:  sha256:9316ca7af41da9e85071b62b9605aa0a6aaeb0463f833c29e7a331e7898f0420
Source225:      https://registry.npmjs.org/parse5/-/parse5-7.3.0.tgz#/npm-parse5-7.3.0.tgz
#!RemoteAsset:  sha256:4b8999acb914830edcd3c5b8fec632b32c6bc759ac3edc86336f5a9e08ba7b92
Source226:      https://registry.npmjs.org/path-key/-/path-key-3.1.1.tgz#/npm-path-key-3.1.1.tgz
#!RemoteAsset:  sha256:d3aedb2807967b7eb37fd11b03b7e3701e725af79c650d0812ff7213f8f882d9
Source227:      https://registry.npmjs.org/picocolors/-/picocolors-1.1.1.tgz#/npm-picocolors-1.1.1.tgz
#!RemoteAsset:  sha256:4c843ba015bec815ac52116162559ab7b4b4efbd3b86f7fcf38f3d770decace6
Source228:      https://registry.npmjs.org/picomatch/-/picomatch-2.3.2.tgz#/npm-picomatch-2.3.2.tgz
#!RemoteAsset:  sha256:d1fcbbae5bc05562d13de7c520c2951699e8262a8317fa6c8bbcd8dcff3bea70
Source229:      https://registry.npmjs.org/pkce-challenge/-/pkce-challenge-5.0.1.tgz#/npm-pkce-challenge-5.0.1.tgz
#!RemoteAsset:  sha256:48c903f98c5591d8d26f16f389d5cb3435459474c645209a79f6241bf4b657b6
Source230:      https://registry.npmjs.org/postcss-selector-parser/-/postcss-selector-parser-7.1.6.tgz#/npm-postcss-selector-parser-7.1.6.tgz
#!RemoteAsset:  sha256:abb9eb373e2173d6ad288186b30618833a060a63b3629a761c30ac58da92192b
Source231:      https://registry.npmjs.org/powershell-utils/-/powershell-utils-0.1.0.tgz#/npm-powershell-utils-0.1.0.tgz
#!RemoteAsset:  sha256:3279874e96384083018649a51e6efa3b383c973e8eac51d6b6bdb7f954a22775
Source232:      https://registry.npmjs.org/powershell-utils/-/powershell-utils-0.2.1.tgz#/npm-powershell-utils-0.2.1.tgz
#!RemoteAsset:  sha256:02d337f7a6d74559939724dd211c3557f86f9ef949a72e2f1816ef9e3e3f59c5
Source233:      https://registry.npmjs.org/proc-log/-/proc-log-6.1.0.tgz#/npm-proc-log-6.1.0.tgz
#!RemoteAsset:  sha256:a031303ac48ac64b22d3d7a065816dc12919d42c72180b51202b3f85f6771b83
Source234:      https://registry.npmjs.org/proggy/-/proggy-4.0.0.tgz#/npm-proggy-4.0.0.tgz
#!RemoteAsset:  sha256:b57a41fd83961ccb48ed95ad7a18341b4bee6319897108ec8088ac767f9259ee
Source235:      https://registry.npmjs.org/promise-all-reject-late/-/promise-all-reject-late-1.0.1.tgz#/npm-promise-all-reject-late-1.0.1.tgz
#!RemoteAsset:  sha256:897bd1724dd484d6660b5ebeeaf316982d350cf0c42306b5873cbb4b035f8a23
Source236:      https://registry.npmjs.org/promise-call-limit/-/promise-call-limit-3.0.2.tgz#/npm-promise-call-limit-3.0.2.tgz
#!RemoteAsset:  sha256:fd78914ba57caecbedbb928fb369510b01fa32e1c0fbca7b63ca16623a7a8968
Source237:      https://registry.npmjs.org/proper-lockfile/-/proper-lockfile-4.1.2.tgz#/npm-proper-lockfile-4.1.2.tgz
#!RemoteAsset:  sha256:549b86ff2774f6bcbe4a65390e3bf1d8d0f3889118101ab3630dc051ebc1ea4b
Source238:      https://registry.npmjs.org/psychoscript/-/psychoscript-0.20.0.tgz#/npm-psychoscript-0.20.0.tgz
#!RemoteAsset:  sha256:3f2dbb52ff5dbe82bf0cd3d53bde87c53c5eb6b58aee06aa94b3163f41f77908
Source239:      https://registry.npmjs.org/read-cmd-shim/-/read-cmd-shim-6.0.0.tgz#/npm-read-cmd-shim-6.0.0.tgz
#!RemoteAsset:  sha256:e2fc48c6b18b3a417beb0cdc0707030753948bd50b6d6ca9ae3813679083c6ef
Source240:      https://registry.npmjs.org/redis/-/redis-6.2.1.tgz#/npm-redis-6.2.1.tgz
#!RemoteAsset:  sha256:968a5d344c7352cee7d48960f4388173f47c42aa658a42ee1552467370878b66
Source241:      https://registry.npmjs.org/@redis/bloom/-/bloom-6.2.1.tgz#/npm-redis-bloom-6.2.1.tgz
#!RemoteAsset:  sha256:7cefb34ec833c54184266bc35f8c8bfa7c848f20bada7dabcaa1df7f0f9f3475
Source242:      https://registry.npmjs.org/@redis/client/-/client-6.2.1.tgz#/npm-redis-client-6.2.1.tgz
#!RemoteAsset:  sha256:9c30c4ab68b20e9c12e6f5ef7e3d1c449aa2f1bab501be4915783c6c8fea57fe
Source243:      https://registry.npmjs.org/@redis/json/-/json-6.2.1.tgz#/npm-redis-json-6.2.1.tgz
#!RemoteAsset:  sha256:3e532d7caa947aac50e79dbaa35ad9143dc6899bff4e3380081d822456442e87
Source244:      https://registry.npmjs.org/@redis/search/-/search-6.2.1.tgz#/npm-redis-search-6.2.1.tgz
#!RemoteAsset:  sha256:c402c6675f638f90eb7df679ac15651d5667d27dbb175099ead4b8cabb1787cd
Source245:      https://registry.npmjs.org/@redis/time-series/-/time-series-6.2.1.tgz#/npm-redis-time-series-6.2.1.tgz
#!RemoteAsset:  sha256:70ce73ccb2108843d280853fe001748dce4ab5d4f10ad068261174c8ab03571d
Source246:      https://registry.npmjs.org/remeda/-/remeda-2.26.0.tgz#/npm-remeda-2.26.0.tgz
#!RemoteAsset:  sha256:df61c6d197aadc6ab17b489103533bbb0223413558d4222411c162155c30b428
Source247:      https://registry.npmjs.org/retry/-/retry-0.12.0.tgz#/npm-retry-0.12.0.tgz
#!RemoteAsset:  sha256:d29ace7117aaa0d6b119027e9a157c238e6899bbb35d03f508ae8d4fa9ca8c9d
Source248:      https://registry.npmjs.org/run-applescript/-/run-applescript-7.1.0.tgz#/npm-run-applescript-7.1.0.tgz
#!RemoteAsset:  sha256:5d181804516c4a693a384272a7bd0e42d17e0d4b301ccfbe408669ccafdcb3e8
Source249:      https://registry.npmjs.org/safe-buffer/-/safe-buffer-5.2.1.tgz#/npm-safe-buffer-5.2.1.tgz
#!RemoteAsset:  sha256:78812f65ae3b98071ce1c9bacbe0666f4220d0b2753c2a11530eb27df440a3b3
Source250:      https://registry.npmjs.org/safer-buffer/-/safer-buffer-2.1.2.tgz#/npm-safer-buffer-2.1.2.tgz
#!RemoteAsset:  sha256:bc0f316a2a1d42296da34fd54831392381bca07d87804b134220ca0cd76f3c49
Source251:      https://registry.npmjs.org/section-matter/-/section-matter-1.0.0.tgz#/npm-section-matter-1.0.0.tgz
#!RemoteAsset:  sha256:3c9b042a38e099cbd00a9bd792042aefb62a70b3f0f1ba1a3cbddf07e5eb1230
Source252:      https://registry.npmjs.org/semver/-/semver-6.3.1.tgz#/npm-semver-6.3.1.tgz
#!RemoteAsset:  sha256:d85045d4300d7d57c891336b95df532e73f34c22ffcd222452b6d08b9d127d5d
Source253:      https://registry.npmjs.org/semver/-/semver-7.8.5.tgz#/npm-semver-7.8.5.tgz
#!RemoteAsset:  sha256:46b6e8c13ad6379321ffede3efef943712a6cbc1c62b213c074eb9c126e28b57
Source254:      https://registry.npmjs.org/seroval/-/seroval-1.6.11.tgz#/npm-seroval-1.6.11.tgz
#!RemoteAsset:  sha256:f9ccc57a91c72be4fb86d8cba79470f14364fa2cee8d4e3c3faaa36b1d61abd7
Source255:      https://registry.npmjs.org/seroval-plugins/-/seroval-plugins-1.6.11.tgz#/npm-seroval-plugins-1.6.11.tgz
#!RemoteAsset:  sha256:9acba5bd18a51e9cdf5898380e4df63f803e1844def64ae1a46f88cff86d556e
Source256:      https://registry.npmjs.org/shebang-command/-/shebang-command-2.0.0.tgz#/npm-shebang-command-2.0.0.tgz
#!RemoteAsset:  sha256:fedbabaa6db26c6be0183f82777dfa852d59a62f8885de93bd32ebc28758958f
Source257:      https://registry.npmjs.org/shebang-regex/-/shebang-regex-3.0.0.tgz#/npm-shebang-regex-3.0.0.tgz
#!RemoteAsset:  sha256:439623fa6aab91600615ec757eaa137fcab40d3b35dda38df7444c15678f20a8
Source258:      https://registry.npmjs.org/signal-exit/-/signal-exit-3.0.7.tgz#/npm-signal-exit-3.0.7.tgz
#!RemoteAsset:  sha256:9d3b58a811ecf6a641537387289274cd14f5bb912a27e4f1f2a74182bca8b795
Source259:      https://registry.npmjs.org/signal-exit/-/signal-exit-4.1.0.tgz#/npm-signal-exit-4.1.0.tgz
#!RemoteAsset:  sha256:4d7ecc73cd9559457209adab0d9a64c50145e5cb1286de92abc75f0a140928a0
Source260:      https://registry.npmjs.org/sigstore/-/sigstore-4.1.1.tgz#/npm-sigstore-4.1.1.tgz
#!RemoteAsset:  sha256:a2746c45926a4a34622d8f9d6a3f288133c4762b1a89916d4b6d1eae8375b1a5
Source261:      https://registry.npmjs.org/@sigstore/bundle/-/bundle-4.0.0.tgz#/npm-sigstore-bundle-4.0.0.tgz
#!RemoteAsset:  sha256:b1ebd091f75345f83c709f9a4e5be06c2c0f80adc7f42c0ab469008367998a3e
Source262:      https://registry.npmjs.org/@sigstore/core/-/core-3.2.1.tgz#/npm-sigstore-core-3.2.1.tgz
#!RemoteAsset:  sha256:c48f55cbf9542761e2bfe54635a569519eefa079bf4f3dbdd018b9425954bb1d
Source263:      https://registry.npmjs.org/@sigstore/protobuf-specs/-/protobuf-specs-0.5.1.tgz#/npm-sigstore-protobuf-specs-0.5.1.tgz
#!RemoteAsset:  sha256:4ddf5b3d2b583714d7358b7d397475c4d1ba437ff7d83a569605d39aeb82b49c
Source264:      https://registry.npmjs.org/@sigstore/sign/-/sign-4.1.1.tgz#/npm-sigstore-sign-4.1.1.tgz
#!RemoteAsset:  sha256:f75c5940721845a20f578052581e0328401f92e9502cb74a7296665da4faa84d
Source265:      https://registry.npmjs.org/@sigstore/tuf/-/tuf-4.0.2.tgz#/npm-sigstore-tuf-4.0.2.tgz
#!RemoteAsset:  sha256:66fba97654e6850703065d461678965f604aba69f6f792b3fed316a6ffba4154
Source266:      https://registry.npmjs.org/@sigstore/verify/-/verify-3.1.1.tgz#/npm-sigstore-verify-3.1.1.tgz
#!RemoteAsset:  sha256:5a23015c1cd2c38e3c492dd96929985247b92f52d2ff0fb948d29edca52bc50a
Source267:      https://registry.npmjs.org/@silvia-odwyer/photon-node/-/photon-node-0.3.4.tgz#/npm-silvia-odwyer-photon-node-0.3.4.tgz
#!RemoteAsset:  sha256:9e4d29b24315611de5a1767ca1b09716f40bb04534836295fe36d80c643974b3
Source268:      https://registry.npmjs.org/sisteransi/-/sisteransi-1.0.5.tgz#/npm-sisteransi-1.0.5.tgz
#!RemoteAsset:  sha256:3d9815e4cbd1beb947ac6bc8e33eb7d4d380e781fff696c2c9b55096af6450a1
Source269:      https://registry.npmjs.org/smart-buffer/-/smart-buffer-4.2.0.tgz#/npm-smart-buffer-4.2.0.tgz
#!RemoteAsset:  sha256:5c1229676755f295a56f1f24ec4291fdecd55f7d45a75363e6e79f844ce52ec5
Source270:      https://registry.npmjs.org/@smithy/core/-/core-3.33.2.tgz#/npm-smithy-core-3.33.2.tgz
#!RemoteAsset:  sha256:01ce4798200c999ed16b932c90adfa63e83cd9b437bd8809c3ac68ced0310612
Source271:      https://registry.npmjs.org/@smithy/credential-provider-imds/-/credential-provider-imds-4.5.2.tgz#/npm-smithy-credential-provider-imds-4.5.2.tgz
#!RemoteAsset:  sha256:13076e90fe049d1147f0f4e63eed51dc7b61b3a676d7a6b36084b9c5d0727666
Source272:      https://registry.npmjs.org/@smithy/eventstream-codec/-/eventstream-codec-4.2.14.tgz#/npm-smithy-eventstream-codec-4.2.14.tgz
#!RemoteAsset:  sha256:34f42607b0756d7ac1251cbb89f24a92a7cb1511c6a23975ddd91fea2d6ef7bd
Source273:      https://registry.npmjs.org/@smithy/is-array-buffer/-/is-array-buffer-2.2.0.tgz#/npm-smithy-is-array-buffer-2.2.0.tgz
#!RemoteAsset:  sha256:f820a32c0dd239af2cdfd76099a7c852adffde7f81262a09e270907fc6eb2c1d
Source274:      https://registry.npmjs.org/@smithy/node-http-handler/-/node-http-handler-4.11.2.tgz#/npm-smithy-node-http-handler-4.11.2.tgz
#!RemoteAsset:  sha256:18fe004c7e6b1ec75d8b9e96fea47fe65b596d32ec075cdcae09a7f3a6bd76ed
Source275:      https://registry.npmjs.org/@smithy/signature-v4/-/signature-v4-5.7.2.tgz#/npm-smithy-signature-v4-5.7.2.tgz
#!RemoteAsset:  sha256:5c5eddf4590b40b21894e8de6ed5facd33af5d0cc31a4316c9b3d4491ab42386
Source276:      https://registry.npmjs.org/@smithy/types/-/types-4.17.2.tgz#/npm-smithy-types-4.17.2.tgz
#!RemoteAsset:  sha256:25141bd3368b188c51e4de6380f74143e11ae93006b90d661971b3684174b1f8
Source277:      https://registry.npmjs.org/@smithy/util-buffer-from/-/util-buffer-from-2.2.0.tgz#/npm-smithy-util-buffer-from-2.2.0.tgz
#!RemoteAsset:  sha256:412defe9dea112a7754dc8d743c202d803d043d23309f9b53be5436c856895ae
Source278:      https://registry.npmjs.org/@smithy/util-buffer-from/-/util-buffer-from-4.5.2.tgz#/npm-smithy-util-buffer-from-4.5.2.tgz
#!RemoteAsset:  sha256:6158c51a5f0f6440de26ab24acf47a9bc3d97bed6a773818620e15cf17e84f76
Source279:      https://registry.npmjs.org/@smithy/util-hex-encoding/-/util-hex-encoding-4.5.2.tgz#/npm-smithy-util-hex-encoding-4.5.2.tgz
#!RemoteAsset:  sha256:b137f56c3a32a49c883d0332e1c14bf413f5d7020395c650035b1f4ea2fa021a
Source280:      https://registry.npmjs.org/@smithy/util-utf8/-/util-utf8-2.3.0.tgz#/npm-smithy-util-utf8-2.3.0.tgz
#!RemoteAsset:  sha256:4a84ad418c08bd50651d961a4162b88d26befe8727d9312ab9533b23a343e7bd
Source281:      https://registry.npmjs.org/@smithy/util-utf8/-/util-utf8-4.2.2.tgz#/npm-smithy-util-utf8-4.2.2.tgz
#!RemoteAsset:  sha256:b8f5f4ab3f6a117afd04cd5be4277670074e50b02319ee806a321507e711d51d
Source282:      https://registry.npmjs.org/socks/-/socks-2.8.9.tgz#/npm-socks-2.8.9.tgz
#!RemoteAsset:  sha256:d439af91301f84eb6baf190928efaba07db399ad9e602bfd4b24ba240cffc1f6
Source283:      https://registry.npmjs.org/socks-proxy-agent/-/socks-proxy-agent-8.0.5.tgz#/npm-socks-proxy-agent-8.0.5.tgz
#!RemoteAsset:  sha256:b8abf30109615f2e39c442ecfabd7c419076c0861dd4095756d34d39ccf1ff51
Source284:      https://registry.npmjs.org/solid-js/-/solid-js-1.9.17.tgz#/npm-solid-js-1.9.17.tgz
#!RemoteAsset:  sha256:1bfc5eb42539e43c877a4c693392106de2456f3807e8fc22de8a74401155b6d0
Source285:      https://registry.npmjs.org/@solid-primitives/event-bus/-/event-bus-1.1.2.tgz#/npm-solid-primitives-event-bus-1.1.2.tgz
#!RemoteAsset:  sha256:5a0a2c95e935f72b39718cc12512d6fefb77e82b3ccc2a301bd29d5dff4f6484
Source286:      https://registry.npmjs.org/@solid-primitives/utils/-/utils-6.4.1.tgz#/npm-solid-primitives-utils-6.4.1.tgz
#!RemoteAsset:  sha256:c5295dd22415e8b60a5af2560e7461954f660bcb591be7c5622e463956d33256
Source287:      https://registry.npmjs.org/spdx-exceptions/-/spdx-exceptions-2.5.0.tgz#/npm-spdx-exceptions-2.5.0.tgz
#!RemoteAsset:  sha256:29df3c51af8373fdf09b58b358c074a7d31bcf294d48aad51affaf959a4cfa9c
Source288:      https://registry.npmjs.org/spdx-expression-parse/-/spdx-expression-parse-4.0.0.tgz#/npm-spdx-expression-parse-4.0.0.tgz
#!RemoteAsset:  sha256:fea7d95340e83a403c73463ea683cdde960029d956a86a023af6e283fd1e82fe
Source289:      https://registry.npmjs.org/spdx-license-ids/-/spdx-license-ids-3.0.23.tgz#/npm-spdx-license-ids-3.0.23.tgz
#!RemoteAsset:  sha256:03367e184dfb0d9f128f1b84da47255fe888e10653c10d2c26f337414457897b
Source290:      https://registry.npmjs.org/ssri/-/ssri-13.0.1.tgz#/npm-ssri-13.0.1.tgz
#!RemoteAsset:  sha256:3e90901a98cadef6986fe2953e6d181f49730d81c7855776a6337fef93bbf1f3
Source291:      https://registry.npmjs.org/string-width/-/string-width-7.2.0.tgz#/npm-string-width-7.2.0.tgz
#!RemoteAsset:  sha256:d7987d06817e5abb594fe84c8b2530dcf1ba180ff0ecafaf001e9f6f96dbaf78
Source292:      https://registry.npmjs.org/strip-ansi/-/strip-ansi-7.1.2.tgz#/npm-strip-ansi-7.1.2.tgz
#!RemoteAsset:  sha256:911adfbd87cb5131f2f7dba013073bd82f4108b874190b44f81c52fb0a6c8b4e
Source293:      https://registry.npmjs.org/strip-bom-string/-/strip-bom-string-1.0.0.tgz#/npm-strip-bom-string-1.0.0.tgz
#!RemoteAsset:  sha256:b792c2d1c7fc770910522ca1ffc29eee02ee38de4fa3a01e7832eb705879c6c6
Source294:      https://registry.npmjs.org/tar/-/tar-7.5.22.tgz#/npm-tar-7.5.22.tgz
#!RemoteAsset:  sha256:a63a255ec20a935c3a3334a6645f9245db36e2319ddf1eb6bc0eab2bfe5b42d7
Source295:      https://registry.npmjs.org/to-regex-range/-/to-regex-range-5.0.1.tgz#/npm-to-regex-range-5.0.1.tgz
#!RemoteAsset:  sha256:3ac14464b34e7b1fa5d9bca45145618654cd2952169c4081cc26688cc33c4b95
Source296:      https://registry.npmjs.org/treeverse/-/treeverse-3.0.0.tgz#/npm-treeverse-3.0.0.tgz
#!RemoteAsset:  sha256:5842a8fd65debcb9e2d9fc4bac256c4004e612c5aaba13e72828cbb3bf2f60d1
Source297:      https://registry.npmjs.org/@tsconfig/bun/-/bun-1.0.9.tgz#/npm-tsconfig-bun-1.0.9.tgz
#!RemoteAsset:  sha256:66f635d5eeabae44807534976913a102cf615b9a045368359c9f79ae6ee2119e
Source298:      https://registry.npmjs.org/tslib/-/tslib-2.8.1.tgz#/npm-tslib-2.8.1.tgz
#!RemoteAsset:  sha256:b6fd0e1e8f02eea9811cb4204bb663f18b9aa4441492554affd960cfba466911
Source299:      https://registry.npmjs.org/tuf-js/-/tuf-js-4.1.0.tgz#/npm-tuf-js-4.1.0.tgz
#!RemoteAsset:  sha256:6697839da72a4f8fde54cf037d984ce3b52962466af283548e245555256b66cd
Source300:      https://registry.npmjs.org/@tufjs/canonical-json/-/canonical-json-2.0.0.tgz#/npm-tufjs-canonical-json-2.0.0.tgz
#!RemoteAsset:  sha256:16a48e41a41fb892c53c17197e71972dd98fbfdc7d972af0f1251a32e4d5dc64
Source301:      https://registry.npmjs.org/@tufjs/models/-/models-4.1.0.tgz#/npm-tufjs-models-4.1.0.tgz
#!RemoteAsset:  sha256:e03fa2ed347527c915026c04810d3b9bcf9893a2176b314aa4c29c945612d18c
Source302:      https://registry.npmjs.org/undici/-/undici-8.12.3.tgz#/npm-undici-8.12.3.tgz
#!RemoteAsset:  sha256:79a1de983c1b393180c47456d6b73caab278a00ea6e37d5c6675f2dcdec2a3e5
Source303:      https://registry.npmjs.org/util-deprecate/-/util-deprecate-1.0.2.tgz#/npm-util-deprecate-1.0.2.tgz
#!RemoteAsset:  sha256:aaa404bc76612e97e6251a5e35e96450fdbdbb6f0a81b6135cf3d72dbfbf9c6b
Source304:      https://registry.npmjs.org/validate-npm-package-name/-/validate-npm-package-name-7.0.2.tgz#/npm-validate-npm-package-name-7.0.2.tgz
#!RemoteAsset:  sha256:8de112154ed3e77fe12d7ac4499e415ff38a5f0535e084b0da2495299b3bb7e6
Source305:      https://registry.npmjs.org/walk-up-path/-/walk-up-path-4.0.0.tgz#/npm-walk-up-path-4.0.0.tgz
#!RemoteAsset:  sha256:1ee138d3dc0263ead35c40604da75d7d56c4fa0ef32dc2e3a7fbac10480ebb54
Source306:      https://registry.npmjs.org/web-streams-polyfill/-/web-streams-polyfill-3.3.3.tgz#/npm-web-streams-polyfill-3.3.3.tgz
#!RemoteAsset:  sha256:6636457aca5e6945fb73671362ae19c9c4e513bb516a53d58c4a2b4d12533e0f
Source307:      https://registry.npmjs.org/web-tree-sitter/-/web-tree-sitter-0.25.10.tgz#/npm-web-tree-sitter-0.25.10.tgz
#!RemoteAsset:  sha256:a13adf5fddeb769655edce551e81fbb11904b9c9be76d95e41da8c4c499d4edc
Source308:      https://registry.npmjs.org/which/-/which-2.0.2.tgz#/npm-which-2.0.2.tgz
#!RemoteAsset:  sha256:306cae87dc682e93c16f0ec27893f8d6c4b798bd8a3b078c53fea88115f4bfb6
Source309:      https://registry.npmjs.org/which/-/which-6.0.1.tgz#/npm-which-6.0.1.tgz
#!RemoteAsset:  sha256:f3d8078ff57411c9c8577e975a6b3360378328d2c7863f98592a7a592b0b0da3
Source310:      https://registry.npmjs.org/write-file-atomic/-/write-file-atomic-7.0.1.tgz#/npm-write-file-atomic-7.0.1.tgz
#!RemoteAsset:  sha256:d08b726b3aae3a0fed5218a0d9a4b2ac8d75d4ad453a9271db55fe38e94eb4cf
Source311:      https://registry.npmjs.org/ws/-/ws-8.21.0.tgz#/npm-ws-8.21.0.tgz
#!RemoteAsset:  sha256:b93039cedca649d431aec686b659e698d6a8ae638e13637b2273a8716074e2ce
Source312:      https://registry.npmjs.org/wsl-utils/-/wsl-utils-1.0.0.tgz#/npm-wsl-utils-1.0.0.tgz
#!RemoteAsset:  sha256:50f14ae6cfe8360cb2259ba3e93305e069036f13251d69d3cbee9e1d4775ca04
Source313:      https://registry.npmjs.org/yallist/-/yallist-3.1.1.tgz#/npm-yallist-3.1.1.tgz
#!RemoteAsset:  sha256:9e1f1a05f0dd0c1dab64ee91ceb9bf55cd44d35368c70edda80a2fdc70a88377
Source314:      https://registry.npmjs.org/zod/-/zod-3.25.76.tgz#/npm-zod-3.25.76.tgz
#!RemoteAsset:  sha256:84efd155bed93270286e793fc951be270b536cbd5b0eeb111f0fa3967201d698
Source315:      https://registry.npmjs.org/zod/-/zod-4.6.7.tgz#/npm-zod-4.6.7.tgz

# Build the Node CLI and Solid terminal interface with the system esbuild sources.
Patch2000:      2000-build-linux-cli.patch
# Load the RISC-V Linux library and use 64-bit pointers in OpenTUI records.
Patch2001:      2001-opentui-node-riscv64.patch

BuildRequires:  gcc-c++
BuildRequires:  go
BuildRequires:  go-rpm-macros
# The esbuild JavaScript API and Go service exchange an exact version handshake.
BuildRequires:  go(github.com/evanw/esbuild) >= 0.28.2
BuildRequires:  go(github.com/evanw/esbuild) <= 0.28.2
BuildRequires:  nodejs >= 26.4
BuildRequires:  nodejs-devel
BuildRequires:  opencode-pty >= 0.6.1
BuildRequires:  opencode-pty(protocol) >= %{pty_protocol}
BuildRequires:  opencode-pty(protocol) <= %{pty_protocol}
BuildRequires:  opentui >= 0.9.18
BuildRequires:  patch
BuildRequires:  ripgrep

Requires:       nodejs >= 26.4
Requires:       opencode-pty%{?_isa} >= 0.6.1
# The PTY client rejects a daemon with a different protocol version.
Requires:       opencode-pty(protocol) = %{pty_protocol}
Requires:       opentui%{?_isa} >= 0.9.18
Requires:       ripgrep

%description
OpenCode is a terminal coding agent with an interactive interface, a
command-line client, and a local API server. It supports multiple model
providers, persistent sessions, file searches, and terminal processes.

# The Node workspace and the OpenTUI loader use separate source roots.
%prep
%autosetup -N
%patch -P 2000 -p1
node %{SOURCE2} %{_sourcedir} %{SOURCE3}
pushd node_modules/@opentui/core
%patch -P 2001 -p1
popd
# Only extract the Unix sources and JavaScript bindings, excluding prebuilt add-ons.
mkdir node-pty
tar -xf %{SOURCE1} -C node-pty --strip-components=1 \
    package/src/unix package/lib package/package.json package/LICENSE
install -Dpm0644 node-pty/LICENSE notices/node-pty/LICENSE

# The upstream build driver requires Bun and downloads platform executables.
# Build the Linux Node bundle and both native add-ons from local inputs.
%build
export GO111MODULE=off GOPATH=%{_datadir}/gocode GOPROXY=off
export ESBUILD_BINARY_PATH="$PWD/esbuild"
go build -trimpath -o "$ESBUILD_BINARY_PATH" github.com/evanw/esbuild/cmd/esbuild
pushd packages/cli
node script/linux-build.mjs
popd
assets="$PWD/packages/cli/dist-node/assets"
arch=$(node -p 'process.arch')
pty="$assets/@lydell/node-pty-linux-$arch"
watch="$assets/@parcel/watcher-linux-$arch-glibc"
install -d "$pty/build/Release" "$watch"
cp -a node-pty/lib node-pty/package.json "$pty/"
addon="$PWD/node_modules/node-addon-api"
%{__cxx} %{build_cxxflags} -std=c++17 -fPIC -shared -DNAPI_DISABLE_CPP_EXCEPTIONS \
    -I%{_includedir}/node -I"$addon" node-pty/src/unix/pty.cc \
    %{build_ldflags} -lutil -o "$pty/build/Release/pty.node"
pushd node_modules/@parcel/watcher
%{__cxx} %{build_cxxflags} -std=c++17 -fPIC -shared -DNAPI_DISABLE_CPP_EXCEPTIONS \
    -I%{_includedir}/node -I"$addon" -DWATCHMAN -DINOTIFY -DBRUTE_FORCE \
    src/binding.cc src/Watcher.cc src/Backend.cc src/DirTree.cc src/Glob.cc src/Debounce.cc \
    src/watchman/BSER.cc src/watchman/WatchmanBackend.cc src/shared/BruteForceBackend.cc \
    src/linux/InotifyBackend.cc src/unix/legacy.cc %{build_ldflags} -o "$watch/watcher.node"
popd

%install
dest=%{buildroot}%{opencode_dir}
assets="$dest/assets"
install -d "$dest" %{buildroot}%{_bindir}
install -pm0644 packages/cli/dist-node/opencode.mjs "$dest/"
cp -a packages/cli/dist-node/assets "$dest/"
pushd node_modules
install -d "$assets/@opentui/core"
cp -a @opentui/core/assets @opentui/core/parser.worker.js "$assets/@opentui/core/"
for file in @silvia-odwyer/photon-node/photon_rs_bg.wasm web-tree-sitter/tree-sitter.wasm
do
    install -Dpm0644 "$file" "$assets/$file"
done
popd
# Terminal notifications use the five short alerts from the CLI asset manifest.
for file in bip-bop-01 bip-bop-03 staplebops-06 nope-03 yup-01
do
    install -Dpm0644 "packages/ui/src/assets/audio/$file.mp3" "$assets/@opencode/ui/audio/$file.mp3"
done
cat > %{buildroot}%{_bindir}/opencode <<'WRAPPER'
#!/bin/sh
export OPENTUI_LIB_PATH=%{_libdir}/libopentui.so.2
bindir=$(dirname "$(readlink -f "$0")")
exec %{_bindir}/node --experimental-ffi --use-system-ca --disable-warning=ExperimentalWarning \
    "$bindir/../%{_lib}/opencode/opencode.mjs" "$@"
WRAPPER
chmod 0755 %{buildroot}%{_bindir}/opencode
install -d %{buildroot}%{bash_completions_dir} %{buildroot}%{_datadir}/zsh/site-functions %{buildroot}%{fish_completions_dir}
%{buildroot}%{_bindir}/opencode --completions bash > %{buildroot}%{bash_completions_dir}/opencode
%{buildroot}%{_bindir}/opencode --completions zsh > %{buildroot}%{_datadir}/zsh/site-functions/_opencode
%{buildroot}%{_bindir}/opencode --completions fish > %{buildroot}%{fish_completions_dir}/opencode.fish

%check
# Verify the installed CLI version, TUI entry point and local server commands.
export OPENCODE_TEST_BIN=%{buildroot}%{_bindir}/opencode
"$OPENCODE_TEST_BIN" --version | grep -Fx 'opencode v%{version}'
"$OPENCODE_TEST_BIN" --help > cli-help.txt
grep -F 'Start the minimal interactive interface' cli-help.txt
grep -F 'Start the v2 API and web server' cli-help.txt
# Check the PTY service protocol and system search executable.
grep -Fx 'const ProtocolVersion = %{pty_protocol}' packages/core/src/persistent-pty/daemon.ts
opencode-pty --version | grep -F '(protocol %{pty_protocol})'
rg --version
# Verify the native LP64 field offsets and a pointer above the 32-bit limit.
node --experimental-ffi --input-type=module - <<'NODE'
import assert from "node:assert/strict"
import { SpanInfoStruct } from "./node_modules/@opentui/core/chunk-node-0d21k9fy.js"
const span = { chunkPtr: 0x100001234n, offset: 11, len: 45, chunkIndex: 3, slotIndex: 4, releaseId: 123n }
const buffer = SpanInfoStruct.pack(span)
assert.equal(buffer.byteLength, 32)
assert.equal(new DataView(buffer).getUint32(8, true), span.offset)
assert.deepEqual(SpanInfoStruct.unpack(buffer), span)
NODE
# Verify the troubleshooting path command resolves XDG directories cleanly.
"$OPENCODE_TEST_BIN" debug paths | grep -F 'config'
# Open the installed TUI on a real PTY and check its version, key hints and exit.
export OPENCODE_TEST_ASSETS=%{buildroot}%{opencode_dir}/assets
export OPENCODE_TEST_VERSION=%{version}
node --test packages/cli/test/linux-terminal.test.mjs

%files
%doc README.md
%license LICENSE notices
%{_bindir}/opencode
%{opencode_dir}/
%{bash_completions_dir}/opencode
%{_datadir}/zsh/site-functions/_opencode
%{fish_completions_dir}/opencode.fish

%changelog
%autochangelog
