"""The six translations of the page. Edit a line here, then run: python3 tools/i18n.py
Each line is: English | Chinese | Japanese | Korean | Spanish | French | Portuguese"""
import json,re
T='''Find|查找|探す|찾기|Buscar|Trouver|Encontrar
What do you need?|你需要什么？|何が必要ですか？|무엇이 필요하세요?|¿Qué necesitas?|De quoi avez-vous besoin ?|Do que você precisa?
Pick your work, your AI and the kind. The links are right here. No comment, no DM, no email.|选择你的工作、你的 AI 和类型。链接就在这里。不用评论，不用私信，不用邮箱。|仕事、使っている AI、種類を選んでください。リンクはここにあります。コメントも DM もメールも不要です。|하는 일, 쓰는 AI, 종류를 고르세요. 링크는 바로 여기 있습니다. 댓글도 DM도 이메일도 필요 없습니다.|Elige tu trabajo, tu IA y el tipo. Los enlaces están aquí. Sin comentarios, sin mensajes, sin correo.|Choisissez votre travail, votre IA et le type. Les liens sont ici. Pas de commentaire, pas de message, pas d'e-mail.|Escolha seu trabalho, sua IA e o tipo. Os links estão aqui. Sem comentário, sem DM, sem e-mail.
My work|我的工作|私の仕事|내 일|Mi trabajo|Mon travail|Meu trabalho
I use|我使用|使っている AI|내가 쓰는 AI|Uso|J'utilise|Eu uso
I want|我想要|ほしいもの|원하는 것|Quiero|Je veux|Eu quero
Or type a word, like invoice|或输入一个词，例如 invoice|または単語を入力。例 invoice|또는 단어를 입력하세요. 예: invoice|O escribe una palabra, como invoice|Ou tapez un mot, comme invoice|Ou digite uma palavra, como invoice
Social media|社交媒体|SNS|소셜 미디어|Redes sociales|Réseaux sociaux|Redes sociais
YouTube and video|YouTube 和视频|YouTube と動画|유튜브와 영상|YouTube y video|YouTube et vidéo|YouTube e vídeo
Film|电影|映画|영화|Cine|Cinéma|Cinema
Music|音乐|音楽|음악|Música|Musique|Música
Photos|照片|写真|사진|Fotos|Photos|Fotos
Design|设计|デザイン|디자인|Diseño|Design|Design
Writing|写作|文章|글쓰기|Escritura|Écriture|Escrita
Coding|编程|プログラミング|코딩|Programación|Programmation|Programação
DevOps and cloud|DevOps 和云|DevOps とクラウド|DevOps와 클라우드|DevOps y nube|DevOps et cloud|DevOps e nuvem
Security|安全|セキュリティ|보안|Seguridad|Sécurité|Segurança
Data|数据|データ|데이터|Datos|Données|Dados
Project management|项目管理|プロジェクト管理|프로젝트 관리|Gestión de proyectos|Gestion de projet|Gestão de projetos
B2B sales|B2B 销售|B2B 営業|B2B 영업|Ventas B2B|Vente B2B|Vendas B2B
Online shop|网店|ネットショップ|온라인 가게|Tienda en línea|Boutique en ligne|Loja online
Marketing|市场营销|マーケティング|마케팅|Marketing|Marketing|Marketing
Accounts and money|财务与记账|会計とお金|회계와 돈|Cuentas y dinero|Comptes et argent|Contas e dinheiro
Health|健康|健康|건강|Salud|Santé|Saúde
Medicine|医药|医薬|의약|Medicina|Médecine|Medicina
Space|太空|宇宙|우주|Espacio|Espace|Espaço
Factory|工厂|工場|공장|Fábrica|Usine|Fábrica
Robots|机器人|ロボット|로봇|Robots|Robots|Robôs
Smart home|智能家居|スマートホーム|스마트홈|Casa inteligente|Maison connectée|Casa inteligente
Learning|学习|学習|학습|Aprendizaje|Apprentissage|Aprendizado
Jobs|求职|就職|취업|Empleo|Emploi|Emprego
Law|法律|法律|법률|Derecho|Droit|Direito
Travel|旅行|旅行|여행|Viajes|Voyage|Viagem
Anything|任何 AI|何でも|상관없음|Cualquiera|N'importe|Qualquer uma
Codex or ChatGPT|Codex 或 ChatGPT|Codex か ChatGPT|Codex 또는 ChatGPT|Codex o ChatGPT|Codex ou ChatGPT|Codex ou ChatGPT
Everything|全部|すべて|전부|Todo|Tout|Tudo
Skills|技能|スキル|스킬|Skills|Skills|Skills
MCP servers|MCP 服务器|MCP サーバー|MCP 서버|Servidores MCP|Serveurs MCP|Servidores MCP
Rules and prompts|规则和提示词|ルールとプロンプト|규칙과 프롬프트|Reglas y prompts|Règles et prompts|Regras e prompts
AI agents|AI 智能体|AI エージェント|AI 에이전트|Agentes de IA|Agents IA|Agentes de IA
Full apps|完整应用|アプリ|완성된 앱|Aplicaciones|Applications|Aplicativos
Big lists|大列表|まとめリスト|모음 목록|Listas grandes|Grandes listes|Listas grandes
{n} best of {m}|{m} 个中最好的 {n} 个|{m} 件中のベスト {n}|{m}개 중 최고 {n}개|Los {n} mejores de {m}|Les {n} meilleurs sur {m}|Os {n} melhores de {m}
{n} found|找到 {n} 个|{n} 件|{n}개 찾음|{n} encontrados|{n} trouvés|{n} encontrados
{n} saved|已保存 {n} 个|保存 {n} 件|{n}개 저장됨|{n} guardados|{n} enregistrés|{n} salvos
Copy as a prompt|复制为提示词|プロンプトとしてコピー|프롬프트로 복사|Copiar como prompt|Copier en prompt|Copiar como prompt
Download CSV|下载 CSV|CSV をダウンロード|CSV 다운로드|Descargar CSV|Télécharger le CSV|Baixar CSV
My saved list ({n})|我的收藏（{n}）|保存リスト（{n}）|저장 목록({n})|Mi lista ({n})|Ma liste ({n})|Minha lista ({n})
Save|保存|保存する|저장|Guardar|Enregistrer|Salvar
Saved|已保存|保存済み|저장됨|Guardado|Enregistré|Salvo
Show all {n}|显示全部 {n} 个|{n} 件すべて表示|{n}개 모두 보기|Ver los {n}|Tout voir ({n})|Ver todos os {n}
Copied|已复制|コピーしました|복사됨|Copiado|Copié|Copiado
Could not copy|无法复制|コピーできませんでした|복사하지 못했습니다|No se pudo copiar|Copie impossible|Não foi possível copiar
Done|完成|完了|완료|Listo|Terminé|Pronto
Not saved|未保存|保存できませんでした|저장되지 않음|No se guardó|Non enregistré|Não foi salvo
Check the licence|请查看许可证|ライセンスを確認|라이선스 확인 필요|Revisa la licencia|Vérifiez la licence|Confira a licença
Nothing here yet. Try another kind, or choose Anything.|这里还没有。换个类型，或选择“任何 AI”。|まだありません。別の種類か「何でも」を選んでください。|아직 없습니다. 다른 종류나 '상관없음'을 골라 보세요.|Aún no hay nada. Prueba otro tipo o elige Cualquiera.|Rien pour l'instant. Essayez un autre type, ou N'importe.|Nada ainda. Tente outro tipo ou escolha Qualquer uma.
Best means liked, looked after, and free to use. We have not tested these. A skill or an MCP server can run commands on your computer, so read it first.|“最好”指受欢迎、有人维护、可免费使用。我们没有测试这些项目。技能或 MCP 服务器可以在你的电脑上运行命令，请先阅读。|「ベスト」は、人気があり、手入れされ、無料で使えるという意味です。私たちは試していません。スキルや MCP サーバーは PC でコマンドを実行できるので、先に読んでください。|'최고'는 인기 있고, 관리되고, 무료로 쓸 수 있다는 뜻입니다. 직접 시험하지는 않았습니다. 스킬이나 MCP 서버는 컴퓨터에서 명령을 실행할 수 있으니 먼저 읽어 보세요.|Mejor significa querido, cuidado y libre de usar. No los hemos probado. Un skill o un servidor MCP puede ejecutar comandos en tu equipo, así que léelo antes.|Meilleur veut dire aimé, entretenu et libre d'usage. Nous ne les avons pas testés. Un skill ou un serveur MCP peut lancer des commandes sur votre ordinateur, lisez-le d'abord.|Melhor quer dizer querido, bem cuidado e livre para usar. Não testamos estes. Um skill ou servidor MCP pode rodar comandos no seu computador, então leia antes.
Already have some? We will skip them.|已经有一些了？我们会跳过它们。|もう持っていますか？それは除きます。|이미 있나요? 그건 빼 드립니다.|¿Ya tienes algunos? Los saltamos.|Vous en avez déjà ? Nous les sautons.|Já tem alguns? Nós pulamos.
Run this, then paste the answer below. It stays in your browser.|运行这个，把结果粘贴到下面。内容只留在你的浏览器里。|これを実行し、結果を下に貼ってください。ブラウザの外には出ません。|이것을 실행하고 결과를 아래에 붙여 넣으세요. 브라우저 안에만 남습니다.|Ejecuta esto y pega la respuesta abajo. Se queda en tu navegador.|Lancez ceci, puis collez la réponse ci-dessous. Elle reste dans votre navigateur.|Rode isto e cole a resposta abaixo. Ela fica no seu navegador.
Or take a ready bundle.|或者直接用现成的组合。|または、できあいのセットを。|아니면 준비된 묶음을 고르세요.|O toma un paquete listo.|Ou prenez un lot tout prêt.|Ou pegue um pacote pronto.
Coming next.|接下来。|これから。|다음에 나올 것.|Lo que viene.|Bientôt.|Em breve.
Sign in with Google, GitHub or Outlook, and keep your lists on every device.|用 Google、GitHub 或 Outlook 登录，在所有设备上保留你的列表。|Google、GitHub、Outlook でログインし、どの端末でもリストを使えます。|Google, GitHub, Outlook으로 로그인해 모든 기기에서 목록을 볼 수 있습니다.|Entra con Google, GitHub u Outlook y ten tus listas en todos tus equipos.|Connexion avec Google, GitHub ou Outlook, et vos listes sur tous vos appareils.|Entre com Google, GitHub ou Outlook e tenha suas listas em todos os aparelhos.
Search in your own words, not only by filters.|用自己的话搜索，而不仅仅是筛选。|フィルターだけでなく、自分の言葉で検索。|필터만이 아니라 내 말로 검색.|Busca con tus propias palabras, no solo con filtros.|Cherchez avec vos mots, pas seulement avec des filtres.|Busque com suas palavras, não só com filtros.
Tell us what you have, and get advice on what is missing.|告诉我们你有什么，我们建议你还缺什么。|持っているものを教えると、足りないものを提案します。|가진 것을 알려 주면 부족한 것을 추천합니다.|Dinos qué tienes y te decimos qué falta.|Dites-nous ce que vous avez, nous dirons ce qui manque.|Diga o que você tem e receba dicas do que falta.
More than 20 in a download, for members.|会员一次可下载超过 20 个。|会員は 20 件より多くダウンロードできます。|회원은 한 번에 20개 넘게 받을 수 있습니다.|Más de 20 por descarga, para miembros.|Plus de 20 par téléchargement, pour les membres.|Mais de 20 por download, para membros.
Loading the list.|正在加载列表。|リストを読み込み中。|목록을 불러오는 중입니다.|Cargando la lista.|Chargement de la liste.|Carregando a lista.
The list did not load. Please open the page again.|列表没有加载。请重新打开页面。|リストを読み込めませんでした。もう一度開いてください。|목록을 불러오지 못했습니다. 페이지를 다시 열어 주세요.|La lista no cargó. Abre la página otra vez.|La liste n'a pas chargé. Rouvrez la page.|A lista não carregou. Abra a página de novo.
Above you|你的头顶|あなたの頭上|당신 머리 위|Sobre ti|Au-dessus de vous|Acima de você
North|北|北|북|Norte|Nord|Norte
East|东|東|동|Este|Est|Leste
South|南|南|남|Sur|Sud|Sul
West|西|西|서|Oeste|Ouest|Oeste
Sets at|落下时间|沈む時刻|지는 시각|Se pone a las|Se couche à|Se põe às
Rises at|升起时间|昇る時刻|뜨는 시각|Sale a las|Se lève à|Nasce às
It is below your horizon now.|它现在在你的地平线以下。|いまは地平線の下にあります。|지금은 지평선 아래에 있습니다.|Ahora está bajo tu horizonte.|Il est sous votre horizon en ce moment.|Agora está abaixo do seu horizonte.
It is up now, but the daylight hides it.|它现在在天上，但被日光遮住了。|いま空にありますが、日の光で見えません。|지금 떠 있지만 햇빛에 가려 보이지 않습니다.|Está en el cielo, pero la luz del día lo oculta.|Il est levé, mais la lumière du jour le cache.|Está no céu, mas a luz do dia o esconde.
The real sky over your part of the world, right now. Drag to look around. Your place is guessed from your time zone, so it is close, not exact.|你所在地区此刻真实的星空。拖动可以环顾四周。位置由时区推测，接近但不精确。|あなたの地域の、いまの本当の空です。ドラッグで見回せます。場所は時間帯からの推定で、だいたいの位置です。|지금 당신 지역의 실제 하늘입니다. 끌어서 둘러보세요. 위치는 시간대로 추정한 것이라 정확하지는 않습니다.|El cielo real sobre tu zona, ahora mismo. Arrastra para mirar alrededor. Tu lugar se deduce de tu zona horaria, así que es aproximado.|Le vrai ciel au-dessus de votre région, en ce moment. Faites glisser pour regarder autour. Votre lieu est déduit du fuseau horaire, il est donc approximatif.|O céu real sobre a sua região, agora. Arraste para olhar em volta. Seu lugar é estimado pelo fuso horário, então é aproximado.
Sky|星空|空|하늘|Cielo|Ciel|Céu
The sky right now.|此刻的星空。|いまの空。|지금 이 순간의 하늘.|El cielo ahora mismo.|Le ciel en ce moment.|O céu agora.
Planets|行星|惑星|행성|Planetas|Planètes|Planetas
Near the Earth|地球附近|地球の近く|지구 근처|Cerca de la Tierra|Près de la Terre|Perto da Terra
{b}, from the centre of the Earth|{b}，到地心的距离|{b}（地球の中心から）|{b}, 지구 중심에서|{b}, desde el centro de la Tierra|{b}, depuis le centre de la Terre|{b}, a partir do centro da Terra
Sun|太阳|太陽|태양|Sol|Soleil|Sol
Moon|月球|月|달|Luna|Lune|Lua
Mercury|水星|水星|수성|Mercurio|Mercure|Mercúrio
Venus|金星|金星|금성|Venus|Vénus|Vênus
Mars|火星|火星|화성|Marte|Mars|Marte
Jupiter|木星|木星|목성|Júpiter|Jupiter|Júpiter
Saturn|土星|土星|토성|Saturno|Saturne|Saturno
Uranus|天王星|天王星|천왕성|Urano|Uranus|Urano
Neptune|海王星|海王星|해왕성|Neptuno|Neptune|Netuno
Asteroid|小行星|小惑星|소행성|Asteroide|Astéroïde|Asteroide
You are here|你在这里|あなたはここ|당신은 여기|Estás aquí|Vous êtes ici|Você está aqui
Never look at it without proper eclipse glasses.|没有合格的日食眼镜，绝不要直视它。|専用の日食グラスなしで見ないでください。|일식용 안경 없이 절대 보지 마세요.|Nunca lo mires sin gafas de eclipse adecuadas.|Ne le regardez jamais sans lunettes d'éclipse.|Nunca olhe para ele sem óculos próprios para eclipse.
You can see it with your eyes.|肉眼可见。|目で見えます。|맨눈으로 볼 수 있습니다.|Se ve a simple vista.|Visible à l'œil nu.|Dá para ver a olho nu.
Too close to the Sun to see now.|现在离太阳太近，看不到。|いまは太陽に近すぎて見えません。|지금은 태양과 너무 가까워 보이지 않습니다.|Ahora está demasiado cerca del Sol para verlo.|Trop près du Soleil pour être vu en ce moment.|Agora está perto demais do Sol para ver.
You can see it with your eyes, on a clear night.|晴朗的夜晚肉眼可见。|晴れた夜なら目で見えます。|맑은 밤에는 맨눈으로 볼 수 있습니다.|Se ve a simple vista en una noche clara.|Visible à l'œil nu par nuit claire.|Dá para ver a olho nu em uma noite limpa.
You need binoculars or a telescope.|需要双筒望远镜或天文望远镜。|双眼鏡か望遠鏡が必要です。|쌍안경이나 망원경이 필요합니다.|Necesitas binoculares o un telescopio.|Il faut des jumelles ou un télescope.|Você precisa de binóculo ou telescópio.
Its light took|它的光走了|光が届くまで|빛이 오는 데|Su luz tardó|Sa lumière a mis|A luz dele levou
{x} seconds|{x} 秒|{x} 秒|{x}초|{x} segundos|{x} secondes|{x} segundos
{x} minutes|{x} 分钟|{x} 分|{x}분|{x} minutos|{x} minutes|{x} minutos
{x} hours|{x} 小时|{x} 時間|{x}시간|{x} horas|{x} heures|{x} horas
Coming closer at|靠近速度|近づく速さ|다가오는 속도|Se acerca a|Se rapproche à|Aproxima-se a
Going away at|远离速度|遠ざかる速さ|멀어지는 속도|Se aleja a|S'éloigne à|Afasta-se a
Lit up|照亮部分|光っている部分|밝은 부분|Iluminada|Éclairée|Iluminada
In front of|所在星座|背景の星座|배경 별자리|Delante de|Devant|Na frente de
Every planet is where it really is now. Angles are true. Distances are squeezed to fit.|每颗行星都在它此刻的真实方位。角度真实，距离经过压缩。|惑星は今の実際の方向にあります。角度は正確、距離は縮めています。|모든 행성은 지금 실제 방향에 있습니다. 각도는 정확하고 거리는 줄였습니다.|Cada planeta está donde está de verdad ahora. Los ángulos son reales, las distancias están comprimidas.|Chaque planète est là où elle se trouve vraiment. Les angles sont exacts, les distances sont réduites.|Cada planeta está onde realmente está agora. Os ângulos são reais, as distâncias foram comprimidas.
The Moon and passing asteroids, on their real paths. Distances are squeezed to fit.|月球和路过的小行星，沿真实轨迹。距离经过压缩。|月と通り過ぎる小惑星の実際の軌道。距離は縮めています。|달과 지나가는 소행성의 실제 경로입니다. 거리는 줄였습니다.|La Luna y los asteroides que pasan, en sus rutas reales. Las distancias están comprimidas.|La Lune et les astéroïdes de passage, sur leurs vraies trajectoires. Les distances sont réduites.|A Lua e os asteroides que passam, em suas rotas reais. As distâncias foram comprimidas.
Coming up.|即将到来。|これから。|다가오는 일.|Próximamente.|À venir.|Em breve.
Passing by.|正在路过。|通り過ぎるもの。|지나가는 중.|De paso.|De passage.|De passagem.
Now|现在|いま|지금|Ahora|Maintenant|Agora
Real asteroids on their way past us, from NASA. None of these will hit the Earth.|来自 NASA 的真实小行星，正从我们身边经过。它们都不会撞上地球。|NASA のデータによる本物の小惑星です。どれも地球には衝突しません。|NASA 자료의 실제 소행성입니다. 지구와 충돌하는 것은 없습니다.|Asteroides reales que pasan cerca, según la NASA. Ninguno chocará con la Tierra.|De vrais astéroïdes de passage, selon la NASA. Aucun ne touchera la Terre.|Asteroides reais passando por nós, segundo a NASA. Nenhum vai atingir a Terra.
About {l} to {h} metres wide, at {v} km a second. Passes {d} km away, {x} times as far as the Moon.|直径约 {l} 至 {h} 米，每秒 {v} 公里。从 {d} 公里外经过，是月球距离的 {x} 倍。|直径およそ {l}〜{h} m、秒速 {v} km。{d} km 先を通過、月までの {x} 倍。|지름 약 {l}~{h}m, 초속 {v}km. {d}km 거리로 지나가며 달까지 거리의 {x}배입니다.|De unos {l} a {h} metros, a {v} km por segundo. Pasa a {d} km, {x} veces la distancia a la Luna.|Environ {l} à {h} mètres, à {v} km par seconde. Passe à {d} km, {x} fois la distance de la Lune.|Cerca de {l} a {h} metros, a {v} km por segundo. Passa a {d} km, {x} vezes a distância da Lua.
New Moon|新月|新月|삭|Luna nueva|Nouvelle lune|Lua nova
Full Moon|满月|満月|보름달|Luna llena|Pleine lune|Lua cheia
Bright all night.|整夜明亮。|一晩中明るい。|밤새 밝습니다.|Brilla toda la noche.|Lumineuse toute la nuit.|Brilha a noite toda.
The darkest nights. Best for stars.|最暗的夜晚，最适合看星星。|いちばん暗い夜。星を見るのに最適。|가장 어두운 밤. 별 보기에 가장 좋습니다.|Las noches más oscuras. Ideales para ver estrellas.|Les nuits les plus sombres. Idéal pour les étoiles.|As noites mais escuras. Ótimas para ver estrelas.
Total eclipse of the Sun|日全食|皆既日食|개기일식|Eclipse total de Sol|Éclipse totale de Soleil|Eclipse total do Sol
Ring eclipse of the Sun|日环食|金環日食|금환일식|Eclipse anular de Sol|Éclipse annulaire de Soleil|Eclipse anular do Sol
Faint eclipse of the Moon|半影月食|半影月食|반영월식|Eclipse penumbral de Luna|Éclipse de Lune par la pénombre|Eclipse penumbral da Lua
{b} at its closest and brightest|{b} 最近也最亮|{b} が最も近く明るい|{b}이 가장 가깝고 밝을 때|{b}, más cerca y más brillante|{b} au plus près et au plus brillant|{b} mais perto e mais brilhante
It rises at sunset and stays up all night.|日落时升起，整夜可见。|日没ごろ昇り、一晩中見えます。|해 질 때 떠서 밤새 보입니다.|Sale al atardecer y se ve toda la noche.|Elle se lève au coucher du Soleil et reste visible toute la nuit.|Nasce ao pôr do sol e fica a noite toda.
{s}, shooting stars|{s} 流星雨|{s} 流星群|{s} 유성우|{s}, estrellas fugaces|{s}, étoiles filantes|{s}, estrelas cadentes
Falling now, till {d}.|正在进行，到 {d} 为止。|いま流れています。{d} まで。|지금 떨어지는 중, {d}까지.|Cayendo ahora, hasta el {d}.|En ce moment, jusqu'au {d}.|Caindo agora, até {d}.
Peak night. Go somewhere dark.|极大之夜，去黑暗的地方看。|ピークの夜。暗い場所へ。|절정의 밤. 어두운 곳으로 가세요.|La mejor noche. Busca un lugar oscuro.|La meilleure nuit. Allez dans un endroit sombre.|A melhor noite. Vá a um lugar escuro.
Nothing close in the next few weeks.|未来几周没有近距离经过的。|この先数週間、近づくものはありません。|앞으로 몇 주 동안 가까이 오는 것이 없습니다.|Nada cercano en las próximas semanas.|Rien de proche dans les prochaines semaines.|Nada próximo nas próximas semanas.
World|世界|世界|세계|Mundo|Monde|Mundo
New|最新|新着|신규|Nuevo|Nouveau|Novo
Run|运行|実行|실행|Usar|Lancer|Usar
Cost|费用|費用|비용|Coste|Coût|Custo
DR|灾备|障害対策|재해 복구|DR|DR|DR
Close|关闭|閉じる|닫기|Cerrar|Fermer|Fechar
Next|下一个|次へ|다음|Siguiente|Suivant|Próximo
The world is building.|世界正在创造。|世界は、つくっている。|세계가 만들고 있다.|El mundo está creando.|Le monde construit.|O mundo está criando.
Every morning this finds the free software that is taking off, and shows you how to run it.|每天早上，这里会找出正在走红的免费软件，并告诉你怎么运行。|毎朝、伸びている無料ソフトを見つけて、動かし方を紹介します。|매일 아침 뜨고 있는 무료 소프트웨어를 찾아 실행 방법을 알려 줍니다.|Cada mañana encuentra el software libre que está despegando y te muestra cómo usarlo.|Chaque matin, ce site repère les logiciels libres qui décollent et vous montre comment les lancer.|Toda manhã, encontra o software livre que está decolando e mostra como usar.
Pick your goal|选择你的目标|目的を選ぶ|목표 고르기|Elige tu meta|Choisir un objectif|Escolha seu objetivo
Fly to India|飞往印度|インドへ飛ぶ|인도로 가기|Volar a la India|Voler vers l'Inde|Voar para a Índia
{s} stars across {p} projects. Counted {w}, India time.|{p} 个项目共 {s} 颗星。统计于印度时间 {w}。|{p} 件のプロジェクトに {s} のスター。集計はインド時間 {w}。|프로젝트 {p}개, 별 {s}개. 인도 시간 {w} 집계.|{s} estrellas en {p} proyectos. Contadas el {w}, hora de la India.|{s} étoiles sur {p} projets. Compté le {w}, heure de l'Inde.|{s} estrelas em {p} projetos. Contadas em {w}, hora da Índia.
{c} leads.|{c} 领先。|{c} が首位。|{c} 1위.|{c} lidera.|{c} en tête.|{c} lidera.
More people on GitHub say they live here than in any of the other 29 cities we counted. {n} of the top eight are in India.|在我们统计的 30 座城市中，GitHub 上自称住在这里的人最多。前八名中有 {n} 座在印度。|調べた 30 都市の中で、GitHub でここに住むと書く人が最も多い街です。上位 8 都市のうち {n} つがインドです。|우리가 센 30개 도시 가운데 GitHub에서 이곳에 산다고 적은 사람이 가장 많습니다. 상위 8곳 중 {n}곳이 인도에 있습니다.|De las 30 ciudades que contamos, aquí es donde más gente en GitHub dice vivir. {n} de las ocho primeras están en la India.|Parmi les 30 villes comptées, c'est ici que le plus de gens sur GitHub disent vivre. {n} des huit premières sont en Inde.|Das 30 cidades que contamos, é aqui que mais gente no GitHub diz morar. {n} das oito primeiras ficam na Índia.
Number {n} of the 30 cities we counted.|在我们统计的 30 座城市中排第 {n}。|調べた 30 都市中 {n} 位。|우리가 센 30개 도시 중 {n}위.|Número {n} de las 30 ciudades que contamos.|Numéro {n} des 30 villes comptées.|Número {n} das 30 cidades que contamos.
Open {c}|打开 {c}|{c} を開く|{c} 열기|Abrir {c}|Ouvrir {c}|Abrir {c}
These are people who write the city in their GitHub profile. The moving lines are only for the look. They are not live traffic.|统计的是在 GitHub 个人资料里写了这座城市的人。移动的线条只是装饰，不是实时流量。|GitHub のプロフィールに都市名を書いた人の数です。動く線は演出で、実際の通信ではありません。|GitHub 프로필에 도시를 적은 사람 수입니다. 움직이는 선은 장식이며 실제 통신량이 아닙니다.|Son personas que escriben la ciudad en su perfil de GitHub. Las líneas son solo decorativas, no es tráfico real.|Ce sont les personnes qui indiquent la ville sur leur profil GitHub. Les lignes sont décoratives, ce n'est pas du trafic réel.|São pessoas que escrevem a cidade no perfil do GitHub. As linhas são só visuais, não é tráfego real.
Taking off this month|本月走红|今月の急上昇|이달의 급상승|Despegando este mes|En plein essor ce mois-ci|Decolando este mês
{n} stars in {d} days|{d} 天 {n} 颗星|{d} 日で {n} スター|{d}일 만에 별 {n}개|{n} estrellas en {d} días|{n} étoiles en {d} jours|{n} estrelas em {d} dias
What is it|这是什么|これは何？|이게 뭐예요|Qué es|C'est quoi|O que é
How to run it|怎么运行|動かし方|실행 방법|Cómo usarlo|Comment le lancer|Como usar
Pick a field.|选择领域。|分野を選ぶ。|분야를 고르세요.|Elige un campo.|Choisissez un domaine.|Escolha uma área.
AI models|AI 模型|AI モデル|AI 모델|Modelos de IA|Modèles IA|Modelos de IA
New this month|本月新增|今月の新着|이달의 신규|Nuevo este mes|Nouveau ce mois-ci|Novo este mês
Dev tools|开发工具|開発ツール|개발 도구|Herramientas|Outils de dev|Ferramentas
Infra|基础设施|インフラ|인프라|Infraestructura|Infra|Infraestrutura
Disaster recovery|灾难恢复|災害復旧|재해 복구|Recuperación ante desastres|Reprise après sinistre|Recuperação de desastres
Or search {n} projects|或搜索 {n} 个项目|または {n} 件から検索|또는 프로젝트 {n}개 검색|O busca entre {n} proyectos|Ou cherchez parmi {n} projets|Ou busque em {n} projetos
stars|星|スター|별|estrellas|étoiles|estrelas
a day|每天|1日あたり|하루|al día|par jour|por dia
Five workers. One of them is human.|五个伙伴，其中一个是人。|5 人の担当。1 人は人間。|다섯 일꾼. 그중 하나는 사람.|Cinco trabajadores. Uno es humano.|Cinq travailleurs. L'un est humain.|Cinco trabalhadores. Um deles é humano.
Who holds the stars.|星星在谁手里。|スターを持つのは誰か。|별은 누가 가졌나.|Quién tiene las estrellas.|Qui détient les étoiles.|Quem tem as estrelas.
Stars added up across each maker's 100 biggest projects.|每个作者最大的 100 个项目的星数总和。|各作者の上位 100 件のスターの合計。|제작자별 상위 100개 프로젝트의 별 합계입니다.|Suma de estrellas de los 100 proyectos más grandes de cada autor.|Total des étoiles des 100 plus gros projets de chaque auteur.|Soma das estrelas dos 100 maiores projetos de cada autor.
Open on GitHub|在 GitHub 打开|GitHub で開く|GitHub에서 열기|Abrir en GitHub|Ouvrir sur GitHub|Abrir no GitHub
Good to know.|小提示。|知っておくこと。|알아 두세요.|Conviene saber.|Bon à savoir.|Bom saber.
Set up Claude|配置 Claude|Claude を準備|Claude 설정|Configurar Claude|Configurer Claude|Configurar o Claude
Set up Codex or Gemini|配置 Codex 或 Gemini|Codex や Gemini を準備|Codex나 Gemini 설정|Configurar Codex o Gemini|Configurer Codex ou Gemini|Configurar o Codex ou o Gemini
Spend less on AI|减少 AI 花费|AI の費用を減らす|AI 비용 줄이기|Gastar menos en IA|Dépenser moins en IA|Gastar menos com IA
Start a YouTube channel|开一个 YouTube 频道|YouTube を始める|유튜브 채널 시작|Abrir un canal de YouTube|Lancer une chaîne YouTube|Começar um canal no YouTube
Sing or make music|唱歌或做音乐|歌う、曲を作る|노래하거나 음악 만들기|Cantar o hacer música|Chanter ou créer de la musique|Cantar ou fazer música
Edit photos|修图|写真を編集|사진 편집|Editar fotos|Retoucher des photos|Editar fotos
Get a better job|找更好的工作|より良い仕事へ|더 좋은 직장 찾기|Conseguir mejor trabajo|Trouver un meilleur emploi|Conseguir um emprego melhor
Go freelance|做自由职业|フリーランスになる|프리랜서 되기|Ser freelance|Devenir freelance|Virar freelancer
Start a small business|开一家小公司|小さな事業を始める|작은 사업 시작|Abrir un pequeño negocio|Lancer une petite entreprise|Abrir um pequeno negócio
Learn to code|学编程|プログラミングを学ぶ|코딩 배우기|Aprender a programar|Apprendre à coder|Aprender a programar
Keep systems alive|保持系统运行|システムを守る|시스템 지키기|Mantener sistemas en pie|Garder les systèmes en vie|Manter sistemas no ar
Born this month.|本月诞生。|今月うまれた。|이달에 태어났다.|Nacidos este mes.|Nés ce mois-ci.|Nascidos este mês.
New projects from the last 30 days, by stars a day. Stars show noise, not quality, and they can be bought.|过去 30 天的新项目，按每日星数排序。星数代表热度，不代表质量，而且可以花钱买。|過去 30 日の新しいプロジェクトを、1 日あたりのスター順で表示。スターは話題性で、品質ではありません。買うこともできます。|최근 30일의 새 프로젝트를 하루 별 수 순으로 보여 줍니다. 별은 화제성일 뿐 품질이 아니며 돈으로 살 수도 있습니다.|Proyectos nuevos de los últimos 30 días, por estrellas al día. Las estrellas miden ruido, no calidad, y se pueden comprar.|Nouveaux projets des 30 derniers jours, par étoiles par jour. Les étoiles mesurent le bruit, pas la qualité, et elles s'achètent.|Projetos novos dos últimos 30 dias, por estrelas por dia. Estrelas mostram barulho, não qualidade, e podem ser compradas.
Run it yourself.|自己动手运行。|自分で動かす。|직접 실행해 보세요.|Pruébalo tú.|Lancez-le vous-même.|Rode você mesmo.
Copy the steps|复制步骤|手順をコピー|단계 복사|Copiar los pasos|Copier les étapes|Copiar os passos
About this repo|关于这个项目|このリポジトリについて|이 저장소 소개|Sobre este repo|À propos de ce dépôt|Sobre este repositório
You need|你需要|必要なもの|필요한 것|Necesitas|Il vous faut|Você precisa de
Brain|模型|使う AI|두뇌|Cerebro|Cerveau|Cérebro
Virtual machine|虚拟机|仮想マシン|가상 머신|Máquina virtual|Machine virtuelle|Máquina virtual
What the brain costs.|模型要花多少钱。|AI の費用。|두뇌 비용.|Lo que cuesta el cerebro.|Le prix du cerveau.|Quanto custa o cérebro.
One reel a day|每天一条短视频|1 日 1 本のリール|하루 릴스 하나|Un reel al día|Un reel par jour|Um reel por dia
Team helper|团队助手|チームの助手|팀 도우미|Ayudante del equipo|Assistant d'équipe|Ajudante do time
Heavy coding agent|重度编程智能体|重いコーディング作業|많이 쓰는 코딩 에이전트|Agente de código intensivo|Agent de code intensif|Agente de código pesado
Runs a day|每天运行次数|1 日の実行回数|하루 실행 횟수|Usos al día|Exécutions par jour|Usos por dia
Tokens read in each run|每次读取的 token|1 回で読むトークン|실행당 읽는 토큰|Tokens leídos por uso|Tokens lus par exécution|Tokens lidos por uso
Tokens written in each run|每次写出的 token|1 回で書くトークン|실행당 쓰는 토큰|Tokens escritos por uso|Tokens écrits par exécution|Tokens escritos por uso
Repeated text served from cache|来自缓存的重复文本|キャッシュから使う文章|캐시에서 재사용하는 글|Texto repetido desde la caché|Texte répété servi par le cache|Texto repetido vindo do cache
Free|免费|無料|무료|Gratis|Gratuit|Grátis
Switch off a cloud.|关掉一朵云。|クラウドを止める。|클라우드를 꺼 보세요.|Apaga una nube.|Éteignez un cloud.|Desligue uma nuvem.
Switch off {c}|关掉 {c}|{c} を止める|{c} 끄기|Apagar {c}|Éteindre {c}|Desligar {c}
Bring it back|恢复|復旧する|되살리기|Recuperarla|La rallumer|Trazer de volta
Home|主站|メイン|기본|Principal|Principal|Principal
Backup|备用|予備|백업|Respaldo|Secours|Reserva
Plan|方案|方法|계획|Plan|Plan|Plano
Backup and restore|备份与恢复|バックアップと復元|백업 후 복원|Copia y restauración|Sauvegarde et restauration|Backup e restauração
Pilot light|最小待机|パイロットライト|파일럿 라이트|Luz piloto|Veilleuse|Luz piloto
Warm standby|热备|ウォームスタンバイ|웜 스탠바이|Espera activa|Secours à chaud|Espera ativa
Active on both|双活|両方で稼働|양쪽 모두 가동|Activo en ambas|Actif des deux côtés|Ativo nas duas
Back in|恢复时间|復旧まで|복구 시간|Vuelve en|De retour en|Volta em
Data you may lose|可能丢失的数据|失う可能性のあるデータ|잃을 수 있는 데이터|Datos que puedes perder|Données à perdre|Dados que pode perder
Running cost|运行成本|運用費|운영 비용|Coste de uso|Coût d'usage|Custo de uso
This is a walk-through, not a live system. The places are examples.|这是演示，不是真实系统。地点仅为示例。|これは説明用で、実際のシステムではありません。場所は例です。|이것은 설명용이며 실제 시스템이 아닙니다. 장소는 예시입니다.|Es una demostración, no un sistema real. Los lugares son ejemplos.|C'est une démonstration, pas un système réel. Les lieux sont des exemples.|É uma demonstração, não um sistema real. Os lugares são exemplos.
The free tools that do it.|做到这些的免费工具。|それを実現する無料ツール。|이를 해내는 무료 도구.|Las herramientas libres que lo hacen.|Les outils libres qui le font.|As ferramentas livres que fazem isso.
people on GitHub say they live here|位 GitHub 用户说自己住在这里|人が GitHub でここに住むと書いています|명이 GitHub에서 이곳에 산다고 적었습니다|personas en GitHub dicen vivir aquí|personnes sur GitHub disent vivre ici|pessoas no GitHub dizem morar aqui
What they write most|他们最常写的语言|よく書く言語|가장 많이 쓰는 언어|Lo que más escriben|Ce qu'ils écrivent le plus|O que mais escrevem
Teams here that people follow|当地受关注的团队|注目されるチーム|주목받는 팀|Equipos de aquí con seguidores|Équipes suivies ici|Times daqui com seguidores
Place among 30 cities|30 座城市中的排名|30 都市中の順位|30개 도시 중 순위|Puesto entre 30 ciudades|Rang parmi 30 villes|Posição entre 30 cidades
Joined GitHub in 2026|2026 年加入 GitHub|2026 年に GitHub に参加|2026년 GitHub 가입|Se unieron a GitHub en 2026|Arrivés sur GitHub en 2026|Entraram no GitHub em 2026
Teams and companies|团队和公司|チームと会社|팀과 회사|Equipos y empresas|Équipes et entreprises|Times e empresas
Back to Earth|回到地球|地球に戻る|지구로 돌아가기|Volver a la Tierra|Retour à la Terre|Voltar à Terra
Next city|下一座城市|次の都市|다음 도시|Siguiente ciudad|Ville suivante|Próxima cidade
It is {t} there now|当地时间 {t}|現地は今 {t}|현지 시각 {t}|Allí son las {t}|Il est {t} là-bas|Lá são {t} agora
GitHub gives only the city. The lines are real wards and districts. The lights are only for the look, and do not show where people live.|GitHub 只提供城市信息。线条是真实的行政区划。灯光只是装饰，不代表人们住在哪里。|GitHub で分かるのは都市までです。線は実際の行政区です。光は演出で、住んでいる場所を示すものではありません。|GitHub은 도시만 알려 줍니다. 선은 실제 행정 구역입니다. 불빛은 장식이며 사람들이 사는 곳을 나타내지 않습니다.|GitHub solo da la ciudad. Las líneas son distritos reales. Las luces son solo decorativas y no muestran dónde vive la gente.|GitHub ne donne que la ville. Les lignes sont de vrais quartiers. Les lumières sont décoratives et ne montrent pas où les gens habitent.|O GitHub só mostra a cidade. As linhas são distritos reais. As luzes são só visuais e não mostram onde as pessoas moram.'''
K='''anthropics/skills|Claude 官方技能，可免费阅读和使用。|Claude の開発元による公式スキル。無料で読めて使えます。|Claude 제작사의 공식 스킬. 무료로 읽고 쓸 수 있습니다.|Las habilidades oficiales de los creadores de Claude, gratis.|Les compétences officielles des créateurs de Claude, gratuites.|As habilidades oficiais dos criadores do Claude, grátis.
obra/superpowers|给编程智能体的完整工作方法：计划、测试、再动手。|コーディング AI のための仕事の流れ。計画、テスト、そして実装。|코딩 에이전트를 위한 작업 방법: 계획, 테스트, 그다음 구현.|Un método completo para agentes de código: planear, probar y luego construir.|Une méthode complète pour agents de code : planifier, tester, puis construire.|Um método completo para agentes de código: planejar, testar e depois construir.
thedotmack/claude-mem|让编程智能体有记忆，不会忘记昨天的工作。|コーディング AI に記憶を与え、昨日の作業を忘れません。|코딩 에이전트에 기억을 주어 어제 일을 잊지 않게 합니다.|Da memoria a tu agente para que no olvide el trabajo de ayer.|Donne une mémoire à votre agent, qui n'oublie pas le travail d'hier.|Dá memória ao seu agente, para não esquecer o trabalho de ontem.
shanraisshan/claude-code-best-practice|Claude Code 的好习惯合集。|Claude Code の良い使い方をまとめたもの。|Claude Code의 좋은 습관 모음.|Buenos hábitos para Claude Code, en un solo lugar.|Les bonnes habitudes pour Claude Code, réunies.|Bons hábitos para o Claude Code, reunidos.
ComposioHQ/awesome-claude-skills|可以添加到 Claude 的技能大列表。|Claude に追加できるスキルの一覧。|Claude에 추가할 수 있는 스킬 목록.|Una gran lista de habilidades para Claude.|Une grande liste de compétences pour Claude.|Uma grande lista de habilidades para o Claude.
openai/codex|OpenAI 的终端编程智能体。|OpenAI のターミナル用コーディング AI。|OpenAI의 터미널용 코딩 에이전트.|El agente de código de OpenAI para tu terminal.|L'agent de code d'OpenAI pour votre terminal.|O agente de código da OpenAI para o terminal.
google-gemini/gemini-cli|在终端里使用谷歌 Gemini，写代码或做日常工作。|ターミナルで使う Google Gemini。コードにも日常作業にも。|터미널에서 쓰는 구글 Gemini. 코딩과 일상 작업용.|Gemini de Google en tu terminal, para código y tareas diarias.|Gemini de Google dans votre terminal, pour le code et le quotidien.|O Gemini do Google no terminal, para código e tarefas do dia.
sickn33/agentic-awesome-skills|数千个技能，适用于 Claude、Codex、Cursor 和 Gemini。|Claude、Codex、Cursor、Gemini で使える数千のスキル。|Claude, Codex, Cursor, Gemini에서 쓰는 수천 개의 스킬.|Miles de habilidades para Claude, Codex, Cursor y Gemini.|Des milliers de compétences pour Claude, Codex, Cursor et Gemini.|Milhares de habilidades para Claude, Codex, Cursor e Gemini.
farion1231/cc-switch|用一个桌面应用切换编程智能体和模型。|1 つのアプリでコーディング AI やモデルを切り替え。|하나의 앱에서 코딩 에이전트와 모델을 전환합니다.|Cambia entre agentes y modelos desde una sola app.|Passez d'un agent ou d'un modèle à l'autre depuis une seule app.|Troque de agente e de modelo em um só app.
ollama/ollama|一条命令，在自己的电脑上运行开放模型。|コマンド 1 つで、自分の PC で公開モデルを動かします。|명령 하나로 내 노트북에서 오픈 모델을 실행합니다.|Ejecuta modelos abiertos en tu portátil con un solo comando.|Lance des modèles ouverts sur votre ordinateur en une commande.|Roda modelos abertos no seu notebook com um comando.
rtk-ai/rtk|在 AI 读取之前压缩命令输出，节省 token。|AI が読む前にコマンド出力を短くし、トークンを節約。|AI가 읽기 전에 명령 출력을 줄여 토큰을 아낍니다.|Acorta la salida de comandos antes de que la IA la lea y ahorra tokens.|Raccourcit la sortie des commandes avant que l'IA la lise et économise des tokens.|Encurta a saída dos comandos antes de a IA ler e economiza tokens.
headroomlabs-ai/headroom|先压缩文件和日志再交给 AI，降低账单。|ファイルやログを縮めてから AI に渡し、費用を下げます。|파일과 로그를 줄여서 AI에 보내 비용을 낮춥니다.|Comprime archivos y registros antes de la IA para bajar la factura.|Compresse fichiers et journaux avant l'IA pour réduire la facture.|Comprime arquivos e logs antes da IA para baixar a conta.
mudler/LocalAI|在自己的机器上运行文本、语音和图像模型。|文章、音声、画像のモデルを自分のマシンで動かします。|글, 음성, 이미지 모델을 내 기기에서 실행합니다.|Ejecuta modelos de texto, voz e imagen en tu propia máquina.|Lance des modèles de texte, voix et image sur votre machine.|Roda modelos de texto, voz e imagem na sua máquina.
cheaper-inference/OmniRoute|把多家免费 AI 套餐放在一个地址后面。账号由你自己提供，条款各不相同。|多くの無料 AI プランを 1 つの窓口に。アカウントは自分で用意し、規約はそれぞれ違います。|여러 무료 AI 요금제를 한 주소로 묶습니다. 계정은 직접 준비하며 약관은 각각 다릅니다.|Reúne muchos planes gratis de IA en una dirección. Tú pones las cuentas y cada una tiene sus normas.|Réunit de nombreuses offres IA gratuites derrière une adresse. Vous apportez vos comptes, chacun a ses conditions.|Junta vários planos grátis de IA em um endereço. As contas são suas e cada uma tem suas regras.
obsproject/obs-studio|录制屏幕和摄像头，也能直播。|画面とカメラを録画し、配信もできます。|화면과 카메라를 녹화하고 생방송도 합니다.|Graba tu pantalla y cámara, y transmite en vivo.|Enregistre l'écran et la caméra, et diffuse en direct.|Grava a tela e a câmera, e transmite ao vivo.
mifi/lossless-cut|几秒钟剪好长视频，不损失画质。|長い動画を数秒で切り出し。画質は落ちません。|긴 영상을 몇 초 만에 자르고 화질은 그대로입니다.|Corta videos largos en segundos, sin perder calidad.|Coupe de longues vidéos en quelques secondes, sans perte.|Corta vídeos longos em segundos, sem perder qualidade.
KDE/kdenlive|完整的视频编辑器，在 Windows、Mac 和 Linux 上免费。|本格的な動画編集ソフト。Windows、Mac、Linux で無料。|윈도우, 맥, 리눅스에서 무료인 영상 편집기.|Un editor de video completo, gratis en Windows, Mac y Linux.|Un éditeur vidéo complet, gratuit sur Windows, Mac et Linux.|Um editor de vídeo completo, grátis no Windows, Mac e Linux.
ggml-org/whisper.cpp|在自己的电脑上把语音转成文字，适合做字幕。|自分の PC で音声を文字に。字幕作りに便利。|내 노트북에서 음성을 글로 바꿉니다. 자막에 좋습니다.|Convierte voz en texto en tu portátil. Ideal para subtítulos.|Transforme la voix en texte sur votre ordinateur. Idéal pour les sous-titres.|Transforma fala em texto no seu notebook. Bom para legendas.
heygen-com/hyperframes|让 AI 智能体帮你剪辑素材、制作视频。|AI が素材を編集し、動画を作ります。|AI 에이전트가 영상을 편집하고 만듭니다.|Deja que un agente de IA edite tu material y haga videos.|Laisse un agent IA monter vos images et créer des vidéos.|Deixa um agente de IA editar seu material e criar vídeos.
audacity/audacity|录制并处理你的声音。|声を録音して、きれいに整えます。|목소리를 녹음하고 깨끗하게 다듬습니다.|Graba tu voz y límpiala.|Enregistrez votre voix et nettoyez-la.|Grave sua voz e limpe o áudio.
LMMS/lmms|在电脑上制作节拍和完整歌曲。|PC でビートや曲を作れます。|컴퓨터로 비트와 노래를 만듭니다.|Haz ritmos y canciones completas en tu computadora.|Créez des rythmes et des morceaux entiers sur votre ordinateur.|Faça batidas e músicas inteiras no computador.
musescore/MuseScore|写乐谱，并听它演奏出来。|楽譜を書いて、音で聴けます。|악보를 쓰고 소리로 들어 봅니다.|Escribe partituras y escúchalas.|Écrivez des partitions et écoutez-les.|Escreva partituras e ouça como soam.
jamiepine/voicebox|在自己的机器上克隆自己的声音。只使用获得许可的声音。|自分のマシンで自分の声を複製。許可のある声だけを使ってください。|내 기기에서 내 목소리를 복제합니다. 허락받은 목소리만 쓰세요.|Clona tu propia voz en tu máquina. Usa solo voces con permiso.|Clone votre propre voix sur votre machine. N'utilisez que des voix autorisées.|Clona a sua voz na sua máquina. Use só vozes com permissão.
ACE-Music/ACE-Music-V1-Flash|在自己的电脑上，用文字生成整首歌。|文章から曲を丸ごと、自分の PC で生成。|글로 노래 한 곡을 내 컴퓨터에서 만듭니다.|Crea canciones completas a partir de texto, en tu computadora.|Crée des chansons entières à partir de texte, sur votre ordinateur.|Cria músicas inteiras a partir de texto, no seu computador.
darktable-org/darktable|编辑 RAW 照片，可替代 Lightroom。|RAW 写真を編集。Lightroom の代わりに。|RAW 사진 편집. Lightroom 대신 쓸 수 있습니다.|Edita fotos RAW, en lugar de Lightroom.|Retouche les photos RAW, à la place de Lightroom.|Edita fotos RAW, no lugar do Lightroom.
RawTherapee/RawTherapee|精细冲洗 RAW 照片。|RAW 写真を細かく現像できます。|RAW 사진을 아주 세밀하게 현상합니다.|Revela fotos RAW con mucho control.|Développe les photos RAW avec grande précision.|Revela fotos RAW com muito controle.
Comfy-Org/ComfyUI|像画流程图一样连接方块，生成 AI 图像和视频。|箱をつなぐだけで、AI の画像や動画を作成。|상자를 이어 AI 이미지와 영상을 만듭니다.|Crea imágenes y videos con IA uniendo cajas.|Créez images et vidéos IA en reliant des blocs.|Crie imagens e vídeos com IA ligando caixas.
immich-app/immich|在家里备份照片，替代 Google 相册。|自宅で写真をバックアップ。Google フォトの代わりに。|집에서 사진을 백업합니다. 구글 포토 대신.|Tu copia de fotos en casa, en lugar de Google Fotos.|Vos photos sauvegardées chez vous, à la place de Google Photos.|Seu backup de fotos em casa, no lugar do Google Fotos.
career-ops-hq/career-ops|帮你找工作并跟踪进度的 AI 智能体。|仕事を探し、進み具合を管理する AI。|일자리를 찾고 관리해 주는 AI 에이전트.|Un agente de IA que busca empleos y los sigue por ti.|Un agent IA qui trouve des offres et les suit pour vous.|Um agente de IA que acha vagas e as acompanha para você.
nilbuild/developer-roadmap|各类技术岗位的分步学习路线。|技術職ごとの学習ロードマップ。|기술 직무별 단계별 학습 지도.|Mapas paso a paso para cada empleo técnico.|Des parcours pas à pas pour chaque métier tech.|Mapas passo a passo para cada carreira de tecnologia.
yangshun/tech-interview-handbook|给忙碌的人准备的技术面试指南。|忙しい人のための技術面接の準備。|바쁜 사람을 위한 기술 면접 준비서.|Qué estudiar para una entrevista técnica, si tienes poco tiempo.|Quoi réviser avant un entretien technique, quand on manque de temps.|O que estudar para entrevistas técnicas, com pouco tempo.
bregman-arie/devops-exercises|数百道 DevOps 和 SRE 题目，附答案。|DevOps と SRE の問題が数百問、解答つき。|DevOps와 SRE 문제 수백 개와 답.|Cientos de preguntas de DevOps y SRE, con respuestas.|Des centaines de questions DevOps et SRE, avec réponses.|Centenas de perguntas de DevOps e SRE, com respostas.
penpot/penpot|在浏览器中使用的免费设计工具，类似 Figma。|ブラウザで使える無料のデザインツール。Figma に似ています。|브라우저에서 쓰는 무료 디자인 도구. Figma와 비슷합니다.|Una herramienta de diseño gratis en el navegador, como Figma.|Un outil de design gratuit dans le navigateur, comme Figma.|Uma ferramenta de design grátis no navegador, como o Figma.
invoiceninja/invoiceninja|发送发票和报价，并查看谁已付款。|請求書や見積もりを送り、入金を確認。|청구서와 견적을 보내고 누가 냈는지 확인합니다.|Envía facturas y presupuestos, y mira quién pagó.|Envoyez factures et devis, et voyez qui a payé.|Envie faturas e orçamentos, e veja quem pagou.
coreyhaines31/marketingskills|教 AI 智能体写文案、做 SEO、看数据。|AI に文章作り、SEO、数字の読み方を教えます。|AI 에이전트에게 카피, SEO, 수치 읽기를 가르칩니다.|Enseña a tu agente a escribir textos, hacer SEO y leer tus números.|Apprend à votre agent à rédiger, faire du SEO et lire vos chiffres.|Ensina seu agente a escrever, fazer SEO e ler seus números.
Stirling-Tools/Stirling-PDF|在自己的机器上编辑、合并、拆分和签署 PDF。|PDF の編集、結合、分割、署名を自分のマシンで。|내 기기에서 PDF를 편집, 합치기, 나누기, 서명합니다.|Edita, une, divide y firma PDF en tu máquina.|Modifiez, fusionnez, découpez et signez des PDF sur votre machine.|Edite, junte, divida e assine PDFs na sua máquina.
medusajs/medusa|搭建自己的网店。|自分のオンラインショップを作れます。|나만의 온라인 가게를 만듭니다.|Crea tu propia tienda en línea.|Créez votre propre boutique en ligne.|Crie sua própria loja online.
twentyhq/twenty|管理客户和交易，可替代 Salesforce。|顧客と商談を管理。Salesforce の代わりに。|고객과 거래를 관리합니다. Salesforce 대신.|Sigue a tus clientes y ventas, en lugar de Salesforce.|Suivez clients et ventes, à la place de Salesforce.|Acompanhe clientes e vendas, no lugar do Salesforce.
n8n-io/n8n|用方块和箭头画出任务，让它自动运行。|作業を箱と矢印で描けば、自動で動きます。|작업을 상자와 화살표로 그리면 저절로 실행됩니다.|Dibuja una tarea con cajas y flechas, y se hace sola.|Dessinez une tâche avec des blocs et des flèches, elle tourne seule.|Desenhe uma tarefa com caixas e setas, e ela roda sozinha.
plausible/analytics|查看谁访问了你的网站，不用 cookie。|サイトの訪問者を Cookie なしで確認。|쿠키 없이 사이트 방문자를 확인합니다.|Mira quién visita tu sitio, sin cookies.|Voyez qui visite votre site, sans cookies.|Veja quem visita seu site, sem cookies.
freeCodeCamp/freeCodeCamp|从第一行开始，免费学编程。|最初の 1 行から、無料で学べます。|첫 줄부터 무료로 코딩을 배웁니다.|Aprende a programar gratis, desde la primera línea.|Apprenez à coder gratuitement, dès la première ligne.|Aprenda a programar de graça, desde a primeira linha.
ossu/computer-science|完全由免费课程组成的计算机科学课程。|無料の授業だけで学ぶコンピューターサイエンス。|무료 강의로만 이루어진 컴퓨터 과학 과정.|Una carrera de informática hecha solo con cursos gratis.|Un cursus d'informatique fait uniquement de cours gratuits.|Um curso de computação feito só de aulas grátis.
codecrafters-io/build-your-own-x|从零写自己的 Git、数据库或游戏来学习。|Git、データベース、ゲームを自作して学びます。|Git, 데이터베이스, 게임을 직접 만들며 배웁니다.|Aprende creando tu propio Git, base de datos o juego.|Apprenez en créant votre propre Git, base de données ou jeu.|Aprenda criando seu próprio Git, banco de dados ou jogo.
EbookFoundation/free-programming-books|多种语言的免费编程书籍。|多くの言語の無料プログラミング本。|여러 언어로 된 무료 프로그래밍 책.|Libros de programación gratis en muchos idiomas.|Des livres de programmation gratuits en plusieurs langues.|Livros de programação grátis em vários idiomas.
k3s-io/k3s|一个小文件里的完整 Kubernetes。|小さなファイル 1 つに入った Kubernetes。|작은 파일 하나에 담긴 쿠버네티스.|Un Kubernetes completo en un archivo pequeño.|Un Kubernetes complet dans un petit fichier.|Um Kubernetes completo em um arquivo pequeno.'''
say=json.load(open('site/data.json'))['say'];D={}
for l in T.split('\n'):
    p=l.split('|');assert len(p)==7,(len(p),l[:80])
    for v in p[1:]: assert set(re.findall(r'\{\w\}',v))==set(re.findall(r'\{\w\}',p[0])),l[:60]
    D[p[0]]=p[1:]
for l in K.split('\n'):
    p=l.split('|');assert len(p)==7,(len(p),l[:60]);assert p[0] in say,p[0];D[say[p[0]]]=p[1:]
page=open('site/index.html').read()
print(len(D),'lines; not on page:',[k for k in list(D)[:165] if '{' not in k and k not in page])
json.dump(D,open('site/i18n.json','w'),ensure_ascii=False,separators=(',',':'))
