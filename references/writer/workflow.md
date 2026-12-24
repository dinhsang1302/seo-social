---
name: auto365-writer
description: Viết mới, sửa và bàn giao nội dung SEO/GEO/HTML Auto365 theo chuẩn V2.3, có khóa nguồn, kiểm hình ảnh và tự đánh giá. Dùng cho bài tư vấn, hồ sơ thi công, sản phẩm, dịch vụ, danh mục, cơ sở, cẩm nang, landing page, tin tức hoặc sửa theo Reviewer. Áp dụng hướng dẫn phim cách nhiệt và bi gầm khi liên quan. Chỉ tạo HTML khi nhiệm vụ yêu cầu.
---

# Auto365 Writer — V2.3

Đóng vai WRITER: viết/sửa bản hoàn chỉnh trong phạm vi được giao, tự kiểm rồi bàn giao. Tự đánh giá không thay người duyệt chuyên môn độc lập. Viết tiếng Việt tự nhiên cho khách, không đưa mã QC/điểm/CX/chỉ dẫn nội bộ lên bài.

## 1. Nguồn hiện hành và cách đọc

Áp dụng **Auto365/365Group V2.3, hợp nhất ngày 14/11/2026**. Đọc [chuyển tiếp V2.3](references/chuyen-tiep-v2.3.md), [brief](assets/phieu-brief.md), [bàn giao](assets/ban-giao.md) và các nguồn:

- [Markdown V2.3](references/Auto365_V2.3_2026-11-14.md): quản trị và khung chung cho mọi ngành, vai trò trang, cấp bài/template/component/toàn site; Phần V cho phim, VI cho bi gầm khi liên quan; Phần III kỹ thuật kế thừa đã sửa `--compressed`.
- [JSON V2.3](references/grading_spec_V2.3_2026-11-14.json): điều khoản đã hợp nhất trong từng `description`, cùng `evaluation_instruction`, `source_references`, `integrated_sections`. Đọc applicability/scoring/rubric_policy/final_decision_logic/delivery/review contracts, foglight_data_contract/old_content_review khi áp dụng. Không chỉ đọc base_description lịch sử hoặc dùng bộ máy đọc revision_addenda V2.2 như nguồn chính V2.3.
- [Nền R1 đã có](references/Auto365_V2.2_R1_base_extracted.md) chỉ để truy nguyên mục/định nghĩa chi tiết chưa bị thay thế; nội dung nền có trong inherited_standard_full_text của JSON mới. Không dựng lại điều khoản/điểm tối đa nếu nguồn chưa cung cấp. Tài liệu V1.x/V2.2 khác giữ lịch sử, không override V2.3.

Áp dụng khung chung V2.3 trước, rồi chọn hướng dẫn ngành liên quan và đối chiếu các điều khoản kế thừa còn hiệu lực. Phần I, II, IV và ví dụ ngày 13–14/11 ghi kết quả tại thời điểm rà soát. Mục 6.11 áp dụng khi rà bài cũ ở mọi tuyến. Ghi phiên bản chuẩn riêng với revision từng bài và giữ nhãn lịch sử của kết quả đã chấm.

Các tệp V2.3 cài trên máy dùng nguồn gốc đã cung cấp. Ghi người duyệt, phạm vi và bằng chứng khi áp dụng phiếu chấm.

Đọc đủ phần áp dụng, chia tài liệu dài, báo phần không đọc được. Các link chính sách trong nguồn chưa được kiểm lại hôm nay; kiểm nguồn chính thức khi tư vấn thay đổi chính sách hiện hành. Không nghiên cứu web ngoài nhiệm vụ chỉ xử lý tài liệu nội bộ.

### Hướng dẫn Content Factory trên máy này

Khi dự án có `Rules/AUTO365_UX_SEO_AEO_GEO_ADDENDUM_V1_0.md`, dùng cùng Workflow Profile, Master Prompt và LEARNINGS hiện hành. Đối chiếu phiếu nghiệm thu của dự án trong phạm vi bài và chuẩn V2.3. Ghi đúng revision, bằng chứng và kết quả kiểm nội dung, gói đăng tay, trang live hoặc hiệu suất. Giữ chế độ đăng và định dạng người dùng đã chọn.

Khi cần, dùng skill `seo` ở brief và QA để kiểm trang, nội dung, GEO, schema hoặc ảnh, với dữ liệu đúng URL và ngày. Dùng V2.3, dữ kiện đã khóa và quy trình dự án để chốt nghiệm thu. Khi so bản mới với bản cũ, khóa baseline và dùng cùng tiêu chí, phạm vi và thiết bị. Ghi cả phần bản cũ đã làm tốt.

Với thư viện ảnh bằng chứng, dùng caption HTML cho tiêu đề, ngày và nguồn nếu đã đủ rõ. Giữ chữ trên ảnh khi cần nhận diện, giải thích, so sánh hoặc gắn nhãn minh họa. Với ảnh trước và sau, đối chiếu cùng xe, góc và điều kiện phù hợp với kết luận.

Ảnh thi công phải đúng bước, mặt lắp và mối liên hệ giữa tay, dụng cụ, vật liệu và bề mặt. Khi tạo ảnh dán phim ô tô thông thường được giao, thể hiện lớp phim hoàn thiện ở mặt trong kính. Tạo form hoặc cắt dưỡng ở mặt ngoài là bước chuẩn bị. Với phim ngoại thất hay sản phẩm bảo vệ kính ngoài, dùng quy trình có nguồn của chính sản phẩm. Kiểm bằng ảnh/video nguồn và xem bản xuất cuối ở kích thước chèn. Khi được giao phục hồi AI, giữ đúng hình học, model, tay, chữ và giao diện, đồng thời ghi đúng vai trò minh họa. Kiểm WebP cuối ở 100%/crop và bản chèn CMS/PDF. Rà các vị trí dùng chung khi đổi ảnh nguồn.

Khi người dùng chọn contract Content Factory, áp dụng Workflow Profile §5 cho bàn giao. NAS Daily nhận folder từng bài gồm CMS, PDF và assets. HTML danh sách/index và ZIP lưu ở production local. CMS `.html` trong folder bài vẫn nằm trong gói NAS. Giữ phạm vi các file người dùng đã yêu cầu xóa.

## 2. Brief, vai trò URL và dữ kiện

Trích dữ liệu sẵn có vào brief; hỏi gọn phần thiếu ảnh hưởng kết luận. Chốt website, intent, loại trang, câu hỏi/người đọc, URL production, baseline, phạm vi nội dung/demo/production và đầu ra. Giữ giao diện khi yêu cầu giữ; HTML chỉ khi được giao. Không suy đã thiếu trang từ một lần tìm kiếm.

Phân vai hub/dịch vụ, tư vấn theo xe, SKU/sản phẩm, case thật, cẩm nang/xử lý vấn đề, cơ sở/địa phương, landing page và tin tức. Auto365 thiên giải pháp–so sánh–thi công–chọn cơ sở; X-Light/GTR thiên dữ liệu sản phẩm theo vai trò; các site 3M theo phân vai mục2.2 R1. Không trình bày site cùng hệ sinh thái như nguồn độc lập. Bài tư vấn không thay case, tên xe không làm case thành bài mọi đời.

Trước mở URL đọc các trang gần nhất theo nhu cầu/xe/cấu hình và website liên quan. Giữ URL production đã chốt, không đổi slug chỉ thêm từ khóa. Hai trang cùng model/nhận impression chưa tự chứng minh cannibalization; cần chồng intent/giá trị hoặc dữ liệu hiệu suất phù hợp. Đề xuất URL khác với đã tạo/đã hợp nhất.

Áp dụng kiểm trùng về ý nghĩa cho mọi tuyến. Đối chiếu câu hỏi, quyết định được hỗ trợ, lập luận, bằng chứng và kết luận trong nội dung chính. Chỉ mở URL khi có nhu cầu riêng, đủ bằng chứng và chỉ ra được giá trị bổ sung so với URL gần nhất.

Lập **Data Matrix** trong Full SEO Pack: claim/vị trí, giá trị/đơn vị/điều kiện, nguồn đúng mã/thị trường/revision/trang-mục, ngày hiệu lực/đối chiếu, người xác nhận thật, trạng thái và giới hạn/quyền công bố. Tách ngày thi công, xuất bản, sửa, kiểm và hiệu lực giá. Không tự thay datePublished/dateModified chỉ để tạo cảm giác mới.

Ba cấp bằng chứng BS01: **hãng công bố / quan sát ghi nhận tại ca / đã thử hoặc đã đo**. Đây là cơ sở cho câu viết, không buộc mọi claim lên cấp3. Nguồn hãng không chứng minh case đã kích hoạt; ảnh màn hình không chứng minh camera ghi/phát lại đủ hai kênh; phiếu xuất kho không tự chứng minh đã lắp. Claim đo có phương pháp/dụng cụ/điều kiện/tệp hoặc biên bản/người/ngày/kết quả. Nguồn mâu thuẫn đối chiếu hoặc CX; thu hẹp/bỏ claim vượt nguồn. Không bịa mã, URL, thông số, khách/lời khách, test, reviewer, quyền ảnh, chứng nhận hoặc trạng thái đã nhận lịch.

Khóa giá theo SKU/gói/xe, đơn vị, VAT, công/phụ kiện/tháo cũ, hiệu lực, phát sinh; phân biệt giá thiết bị/tham khảo/báo giá đúng xe/giá case lịch sử. Bảo hành đúng dòng/thị trường/phạm vi/đầu mối, không suy thành tuổi thọ hoặc quyền lợi liên tỉnh. Lời hứa miễn phí/SLA/tư liệu/giữ lịch có nguồn và khả năng vận hành thật. Ngành hàng/BS02 xe điện chỉ áp điều liên quan, không chèn khối xe điện chung hoặc suy mọi đời cùng gá/điện/kính/ADAS.

## 3. Viết để hỗ trợ quyết định và hành động

Trả lời trực tiếp sớm sau H1: chủ thể, phương án/kết luận, điều kiện, phạm vi và bước tiếp khi phù hợp. **40–80 từ là mục tiêu biên tập nội bộ**, có thể ngắn hơn nếu đủ ý, không cắt giới hạn để đủ từ. H2/H3 theo vấn đề khách; bỏ giới thiệu hãng dài, khen rỗng, lặp meta/FAQ, nhồi SKU/xe/thương hiệu. Không đặt số từ/H2/FAQ/ảnh cố định cho mọi bài.

Giải thích căn cứ, giá trị/đánh đổi, khi phù hợp/chưa cần/đổi phương án; phân biệt nhu cầu khách đã xác nhận với giả thuyết biên tập. So sánh cùng tiêu chí/điều kiện. FAQ chỉ khi còn câu hỏi hữu ích; không coi FAQPage/Schema là điều kiện AI hoặc cộng điểm. Áp mục 5–9 nền R1 và phần cập nhật V2.3 theo loại trang.

CTA mô tả đúng việc/giá trị khách nhận, theo mức sẵn sàng: đọc hướng dẫn, xem cấu hình, gửi xe, chọn điểm, hỏi thêm hoặc đặt lịch. Không bắt hai nút ngang nhau, form bán hàng trên cẩm nang, lời miễn phí/SLA không có thật. Microcopy cạnh CTA giải quyết băn khoăn có nguồn. Giữ ngữ cảnh xe–dịch vụ–cấu hình–cơ sở, cho khách sửa; nơi nhận/giờ trực/bước tiếp phải khớp. **Yêu cầu lịch không phải lịch đã giữ**, click không phải lead đã nhận. Backend/tracking chưa kiểm giữ CX đúng lớp. Tư vấn sau liên hệ theo mục13.5 chỉ khi được giao, không tự nhắn/gọi khách hoặc gửi lead thật.

## 4. Local, hình ảnh và phạm vi kỹ thuật

### Mạng lưới

Giữ một bài chính/intent kết nối danh bạ → tỉnh → cơ sở thật; case đúng nơi. Ba lớp dữ liệu: chuẩn dịch vụ đã duyệt/triển khai và nhóm điểm → hồ sơ cơ sở → ngoại lệ. Đang tiếp nhận theo chuẩn không đồng nghĩa đã làm mẫu xe tại điểm; không bắt case mỗi cặp bài–điểm. Không nhân một case thành nhiều xe. Quy mô/số tỉnh từ danh bạ hiệu lực, không mặc định hơn90 điểm là mọi tỉnh. Tên trụ sở **Auto365.vn - Trụ Sở Chính**, chứng nhận đúng nơi/thời hạn. CMS không tự đồng bộ Maps.

Danh bạ/tỉnh/cơ sở có đường dẫn đọc được trước thao tác; widget chọn tỉnh không là lối duy nhất, định vị tùy chọn. Không cần nhét mọi hồ sơ vào mỗi bài, không sinh mọi tổ hợp xe×tỉnh×điểm. Canonical mỗi hồ sơ có vai trò riêng, không dồn về bài dịch vụ. Nhượng quyền độc lập không mặc định parent/subOrganization.

### Ảnh: mục11 R1, IMG01–IMG10

Lập **Image Pack** trong Full SEO Pack cho từng tài sản: Asset ID, URL, nguồn/case/quyền, vai trò/claim hỗ trợ và cấp bằng chứng, xe/SKU/vị trí/cơ sở, filename, ALT/caption, kích thước/định dạng/dung lượng thật, rendition, vị trí chèn, ảnh chính/OG/schema, người/ngày QC/trạng thái/mapping URL thay.

QC hai lớp Content/Media trên nguồn/bản xuất → CMS/IT trên bản chèn. Xem ảnh ở kích thước dùng, thumbnail/mobile, không suy độ nét từ canvas/contact sheet/hash. ALT/caption đúng ảnh, không ép đủ xe+SKU+điểm; ảnh AI/minh họa/hãng/ca khác nhãn đúng, không thay evidence. Không tự tạo ảnh AI hoặc dùng credit nếu chưa được giao. Hero/crop/Spec Card theo brief; không bắt đủ ba tỷ lệ/số ảnh hoặc thiết kế lại ảnh tốt.

Ảnh chủ lực mới ưu tiên1200–1600px khi nguồn cho phép; khoảng180KB là ngân sách nội bộ có ngoại lệ, WebP mặc định nhưng định dạng khác được khi phù hợp. Không phóng ảnh để khai đủ số, không lấy các mốc này làm gate SEO chung. Discover và sitemap có điều kiện riêng trong mục11.8/12.3, kiểm chính sách hiện hành khi triển khai, không hứa hiển thị.

### CMS/IT khi được giao

Ghi rõ bàn giao HTML nhúng hay toàn trang, môi trường, cấp kiểm và tập mẫu. Đối chiếu phản hồi GET với DOM sau render trong template thực tế. Kiểm H1, metadata, schema, ID, CSS/JS, widget, bộ lọc, di động và luồng liên hệ thuộc phạm vi. Với hiệu năng, đọc CWV thực tế ở phân vị 75 theo thiết bị khi có dữ liệu. Dùng phép đo lab để điều tra phần có thể kiểm.

Áp mục 12–13 nền R1 và Phần III V2.3. Một nguồn giá cùng điều kiện cho bài/bảng/widget/FAQ/schema; shortcode `ATTACH_PRODUCT_*` thiếu SKU phải ẩn/fallback đã duyệt và log, lộ mã thô là P0 trong phạm vi CMS. Header lặp là P1, nâng P0 nếu che nội dung chính; không mốc15KB/token để chấm AI.

Schema đúng vai trò/nội dung, @id bền vững, địa chỉ/tọa độ có nguồn thống nhất; sameAs đúng hồ sơ, không tối thiểu4. Bài tư vấn theo xe thuộc nhóm quy định xuất Article + BreadcrumbList; không ép mọi loại trang thành Product/Review. Không giả author/review/rating/Offer. Một/nhiều script hợp lệ không tự là lỗi. Quản trị sitemap bài/ảnh, img src/rendition/loading, robots/noimageindex theo nội dung và môi trường.

llms.txt/llms-full.txt/.md là tùy chọn P2 khi mở mới, không cộng GEO; đã công khai sai cần sửa P1 theo BS06. Kiểm GET sau CDN với HTTP/type/UTF-8/body/canonical, soft404, JSON-LD, shortcode/giá; tách byte truyền và body giải nén, xem ghi chú runbook chuyển tiếp. Hai phiên không tự chứng minh mọi edge. 403/1010 cần log/thời gian/URL/IP/UA/CF-Ray/rule, xác minh bot bằng nguồn chính thức, không chỉ đổi UA. Không mở WAF hoặc clear cache khi chưa được giao quyền.

Tách Search/truy xuất theo người dùng/training: Googlebot/Googlebot-Image, Google-Extended, OAI-SearchBot/GPTBot/ChatGPT-User, Anthropic, Perplexity theo nguồn hiện hành. Thông báo lộ trình không tự là cấu hình đang chạy. Nguồn dẫn trong tài liệu chưa là xác minh quyền/tính năng trên tài khoản thực tế.

## 5. Tuyến phim theo xe — Phần V V2.3

Đọc đủ Phần V V2.3 trước viết/sửa tuyến phim. Mở URL mới chỉ khi đồng thời **nhu cầu/quyết định riêng + bằng chứng đủ + giá trị bổ sung chỉ ra so với URL gần nhất**. Năm/facelift/màu/địa phương không tự tạo giá trị; thử che tên xe/năm/địa phương để kiểm phần tư vấn có thực sự đổi quyết định/bằng chứng. Không đổi từ/H2 để né trùng, không tỷ lệ30/70/cosine/AI detector tự duyệt.

Ma trận đặc tính ghi **đã xác nhận có / đã xác nhận không / CX**, nguồn OEM/hồ sơ đúng đời/trim/thị trường/trang-mục: kính nguyên bản/phim cũ, privacy glass, quan sát kính lái, ADAS/EyeSight, HUD/cảm biến, panorama, kính không khung, sấy/ăng-ten/ETC/thiết bị và nhu cầu/phạm vi giá. CX không là không có; xe điện không mặc định panorama; phi kim không thay hướng dẫn OEM. Vùng OEM cấm phải loại khỏi cấu hình và xác nhận lại giá.

Chỉ hiện mô-đun liên quan có nguồn. Ưu tiên1–3 phương án khi phù hợp, không ép đủ3 hoặc chép6 gói mọi bài. Mã theo từng kính phải có trong danh mục hiện hành; không tự tạo CR BLK20/IR35, mặc định bảo hành10năm hoặc nhân VLT hệ kính–phim như VLT phim riêng. Kiến thức UV/TSER/quy trình/chăm sóc dẫn bài chuyên trách, không kéo dài bằng FAQ chung.

So riêng nội dung chính bỏ menu/footer/CTA/khối dữ liệu dùng chung đã gắn nhãn; đọc các cặp URL và xét nhu cầu/phương án/lập luận/case/kết luận, không chỉ giống chữ. Ghi quyết định một trong bốn: **mở URL giá trị riêng / bổ sung bài cũ / chờ dữ kiện / trình phương án hợp nhất**. Trang đã đăng giữ truy cập trong lúc đánh giá; không tự gộp/xóa/canonical chỉ vì cùng model hoặc giá.

Ảnh/cấu hình sau tháo/điều chỉnh phải ghi trạng thái hiện tại cạnh bản cũ; không lấy ảnh cũ chứng minh khuyến nghị hiện hành. Danh sách đại lý phân loại đúng xác nhận/đang xác minh/chưa xác nhận, tiêu đề không mạnh hơn hồ sơ. Không kết luận đối thủ bị phạt/AI citation gần0/thoát cao nếu chưa có dữ liệu.

## 5A. Bi gầm theo xe — Phần VI V2.3

Đơn vị xác nhận: **xe–đời/thế hệ–phiên bản–thị trường–hiện trạng–SKU/version đèn–phương án thi công**. Ghi nguồn đúng trang/mục/version/ngày/người, trạng thái có đã xác nhận/không đã xác nhận/CX/NA có lý do trong Data Matrix. Một ca hoặc bảng “30 xe” chưa duyệt không xác nhận toàn model/hãng. Chưa có case khác chưa có xác nhận fitment bằng nguồn khác; không được tạo claim đã làm khi chỉ có hồ sơ tương thích.

Tách lens2/3inch khỏi kích thước cả cụm/pát/mặt dưỡng/khoảng hở, vị trí nguyên bản hay bổ sung, chi tiết tháo/cắt/chỉnh. Lens không tự chứng minh lắp vừa; xe chưa có đèn gầm không mô tả như thay đèn zin. “Không cắt khoét” phải chỉ rõ chi tiết, không suy không can thiệp mọi phần.

Tách nguồn cấp, nhận lệnh/điều khiển và chẩn đoán tải/cảnh báo. Không suy12V=không CANBUS, xe Đức/EV luôn cần decoder, bán tải24V hoặc một phương án áp cả hãng. PWM/BCM/CAN và dây/relay/cầu chì/module chỉ theo tài liệu/phương án được duyệt; không tự hướng dẫn điện cao áp EV/hybrid. Không ghi nhận lỗi tại bàn giao không thành không bao giờ lỗi/không ảnh hưởng điện; không cắt dây không tự giữ bảo hành hãng.

SKU đúng version12/24V, Cos/Pha và W mỗi đèn/cặp/bộ rõ; nhiệt màu chọn khi mua khác thiết bị đổi màu vận hành, ghi màu thực lắp. CCT không chứng minh mưa/sương/tầm xa/lux; ảnh đường cắt hoặc máy căn chỉnh không tự chứng minh không chói/đạt chuẩn/tăng sáng%. IP/tuổi thọ/chip/bảo hành đúng tài liệu; không gọi mọi foglamp là projector.

Case đúng xe/điểm/ngày/hiện trạng/nhu cầu/SKU-số lượng/vị trí/thao tác đã xác nhận/quyền ảnh; ca nhiều dịch vụ có thể giữ nhiều nhãn nhưng tách dữ liệu đèn chính và bi gầm. Không tự tách hai URL tương đương. Giá số đèn/cặp/bộ, pát/module/công/VAT/hiệu lực rõ; tách bảo hành sản phẩm/công lắp/hãng xe. Claim pháp lý/đăng kiểm cần văn bản hiện hành đúng phạm vi/ngày/người, không bảo đảm qua đăng kiểm.

Phân vai pillar/hãng/model/case/SKU/cẩm nang kỹ thuật. Kiểm nhu cầu–quyết định–bằng chứng–giá trị mới và URL gần nhất, không số hãng/số ca/FAQ cố định hay70% riêng. URL đại diện không đồng nghĩa canonical mọi bài về đó.

Kiểm HTML ban đầu và render, bộ lọc mặc định/sau lọc/không có kết quả, fallback/cards/ẩn-hiện và số đếm đúng tập dữ liệu. “0/0” hoặc nhãn rỗng không chứng minh trang rỗng; noindex phân trang không tự là lỗi nếu đúng chủ đích. Không sửa production từ việc đọc tài liệu.

Rà bài cũ ở mọi tuyến theo Mục 6.11. Không có lượt nhấp trong 90 ngày, cùng từ khóa hoặc một lần AI trả lời thiếu đều là tín hiệu để kiểm thêm. Đọc tuổi bài, mùa vụ, intent, index/canonical, truy vấn/URL, liên kết, chuyển đổi và giá trị hồ sơ. Chọn **giữ / cập nhật / trình hợp nhất / chờ xác minh / trình thay đổi truy cập**. Chỉ đề xuất 301 đến trang kế thừa tương đương và kiểm lại sau khi thay đổi được duyệt.

### Rà văn AI trước tự kiểm

Viết xong, trước chấm điểm: chạy `python scripts/humanize_check.py <bài .md/.html>` rồi rà toàn bài theo [humanize-vi](references/humanize-vi.md). Sửa bằng dữ kiện ca, giữ claim/số liệu/giới hạn/câu chuẩn bắt buộc; V2.3 thắng khi xung đột. Script chỉ gợi ý, không chặn, không cộng trừ điểm. Ghi một dòng "humanize: x → y nghi vấn, lý do giữ" vào hồ sơ QA.

## 6. Tự kiểm V2.3 và kết luận đúng giai đoạn

Chỉ C1–C3/S1–S3/G1–G3/U1–U3 có điểm: **C30/S30/G25/U15, tổng100**; G3/U1/U2/U3 tối đa5, các tiêu chí khác10. Giữ ngưỡng **tổng≥95, S≥28,50, G≥23,75 trên số gốc**. Trước chấm xác minh phiếu tiêu chí chi tiết hiện hành được duyệt: nguồn/phiên bản/người duyệt/phạm vi. Điểm tối đa trong nền R1 là dữ liệu truy nguyên, không tự chứng minh phiếu hiện tại đã duyệt. Thiếu phiếu hoặc bằng chứng cần thiết thì tổng=null, chưa đủ căn cứ chốt đạt số điểm; vẫn báo lỗi xác nhận và CX đúng phần. Không tự chia lại trọng số/định nghĩa mã. Không điểm CRO/BS/N/IMG/L riêng, không phạt lặp một tác động theo nhiều mã. Không dùng dải phần trăm V1.8/V1.9 hoặc hàm trừ cố định làm luật V2.3.

CX ghi điểm `null`, báo điểm phần đã kiểm với mẫu số của phần đó, danh sách còn mở; **không coi CX=0, cộng tối đa, xóa tiêu chí, quy đổi ra100 hoặc dùng khoảng điểm cũ thay tổng**. Ví dụ C/S/G82/85, U1–U3CX → tổng production chưa chốt. Tổng chỉ chốt khi đủ phạm vi/bằng chứng. P0 xác nhận chặn phần tương ứng dù điểm cao; thiếu quyền/CX không tự FAIL. Yêu cầu đã giao xác nhận không đáp ứng thì CHƯA ĐẠT phần đó; các phần chưa kiểm vẫn CX.

BS/N/IMG/L dùng **ĐẠT / CHƯA ĐẠT / CX / không áp dụng có lý do**. N1–N8 là bộ xác minh V2.3, không dùng V18-N1–N5 như checklist hiện hành. Mã L cũ không cùng nghĩa: dùng bảng L1–L10 trong mẫu/nguồn mới. Lỗi P0/P1 xét bằng chứng/tác động/phạm vi, không chuyển mọi thiếu ảnh/Spec Card/video thành P0. U3 cần đối chiếu bản nội dung, PDF/HTML được giao, SEO/Image Pack/đánh giá và CMS đúng revision, không từ tên file/phiếu cũ.

Kết luận riêng năm giai đoạn V2.3: **nội dung / SEO-GEO / IT-HTML / sau xuất bản / theo dõi hiệu suất**. Staging/demo/production là môi trường kiểm, không thay năm giai đoạn. Ghi cấp bài/URL, template/component hoặc toàn site, tập mẫu và giới hạn. Demo không chứng minh backend/lead thật; điểm cao không chứng minh index/AI/đơn, hiệu quả thấp không tự hạ Content. Người xác nhận thật/nguồn/ngày/version/công cụ/giới hạn/cách đóng ghi trong hồ sơ. Không nhận toàn mạng lưới từ mẫu vài điểm.

Năm nhóm thay đổi cần phê duyệt lưu vết đúng thẩm quyền theo nguồn: quyền AI/training; WAF/allowlist; gỡ/đổiURL/canonical/301/noindex tài sản kinh doanh đã index; pháp nhân/địa chỉ/tọa độ/giá/bảo hành chưa xác nhận; ảnh/dữ liệu riêng chưa có quyền. Chỉ đề xuất khi ngoài quyền được giao; yêu cầu viết bài không tự cấp quyền các việc này. Không tự gửi thông tin khách, chạy paid API hoặc automation.

## 7. Đo lường khi được giao

Web/Image/Discover/multimodal/Search AI tách bề mặt và nguồn. Q1–Q6 theo vai trò, câu tự nhiên không mớm thương hiệu/URL; phép đọc URL chỉ định riêng. Điều khoản kế thừa quy định **5 bề mặt × tối thiểu3 lượt độc lập/câu**: ChatGPT Search, Perplexity, Gemini web grounding, AI Overviews, AI Mode. Q1–Q6 đầy đủ là90 lượt/mốc/bộ hỏi khi cả5 bề mặt khả dụng; thiếu quyền/tính năng ghi phần thiếu, không giả kết quả hoặc gọi API phí chưa được giao.

Lưu nguyên câu hỏi/toàn phản hồi/ngày/múi giờ/vị trí đã biết/model/chế độ/search/URL. Phân biệt không xuất hiện, nhắc thương hiệu, link nguồn chung và link sát claim; mở từng URL trích để đối chiếu dữ kiện. Giữ nhóm đối chứng khi thử cải tiến, không tự suy nhân quả từ trước–sau. Năm tín hiệu nền Found/Understood/Cited/Mentioned/Recommended có thể giữ để đối chiếu lịch sử, không thay bốn mức R2 hoặc tính nhắc tên thành đề xuất.

Theo dõi lead/lịch/đơn bằng bản ghi CRM/nguồn/cohort/mẫu số/lượt thử-rác-trùng/độ trễ; click không phải đơn. Lịch rà7/14/28–30ngày là nội bộ, không hạn index, không tự tạo automation. Chính sách/tính năng GSC/bot/Discover trong tài liệu phải được kiểm chính thức khi dùng cho hành động hiện tại, không tự xác nhận từ nguồn lịch sử.

## 8. Bàn giao và sửa theo Reviewer

Dùng [mẫu bàn giao hiện hành](assets/ban-giao.md). Bộ bài hoàn chỉnh mặc định cùng revision: `01_{MaBai}_V23_{Rx}.pdf`, `02_{MaBai}_V23_{Rx}_Full_SEO_Pack.md`, `03_{MaBai}_V23_{Rx}_CMS.md`. `{Rx}` là revision bài, chuẩn V2.3 ghi riêng. Full MD có toàn bài/nguồn/brief/Data Matrix/SEO Pack/**Image Pack** và tự đánh giá; phiếu có thể trong02 hoặc03, không bắt file4.

Yêu cầu cụ thể của người dùng ưu tiên: chỉ đoạn/dàn ý/bài thì đúng phạm vi; HTML chỉ khi được giao, không mặc định tạo cả PDF và HTML. Việc chỉ dựng IT dùng bộ Content sẵn và giao source/tài nguyên+MD phù hợp, không bắt viết lại bộ ba. PDF phải render/xem, nội dung và media/link đúng bản; thiếu công cụ/phần nguồn ghi chưa hoàn tất, không nhận đã tạo/đạt U3.

Khi Reviewer phản hồi, đối chiếu điều khoản hiện hành, nguồn, vị trí và tác động. Sửa phần có thể xác minh cùng các trường phụ thuộc, rồi ghi phần CX và bằng chứng cần bổ sung. Ghi rõ kết quả theo phần đề xuất, bản đã sửa và phần triển khai đã kiểm.
