# Các Bước Thực Hiện Đồ Án Data Mining

## Phần I: Problem Definition & Business Understanding
**Mục tiêu:** 
- Provide background information about the business domain or industry related to your dataset (e.g., retail, finance, healthcare, e-commerce, telecommunications).
- Clearly describe the business challenge or opportunity that can be addressed through data mining.
- The focus should be on understanding behavior, discovering structure, or uncovering hidden patterns, rather than only predicting outcomes.

### 1.1 Data Mining Objective
- Clearly define the data mining task(s) involved in your project.
- Justify why these data mining tasks are appropriate for the business problem.

### 1.2 Business Value
- Explain how the discovered patterns or insights can support business decisions.

### 1.3 Assumptions and Limitations
- List any assumptions made about the data or business context, and discuss limitations such as data quality, scope, or generalizability of findings.


## Phần II: Dataset Selection & Understanding
**Mục tiêu:** 
- Select a real-world dataset relevant to your business problem.
- The dataset may be structured or transactional data.
- Clearly describe:
  - Data source
  - Size of the dataset
  - Types of attributes
  - Data collection context (if available)

### 2.1 Xác định tiêu chí đánh giá
- Số lượng tin, chất lượng features (đủ để train model), độ khó crawl, tỷ lệ tin chính xác.
**Ví dụ:**
- Khối lượng dữ liệu: cần ít nhất 3,000–5,000 tin chung cư Hà Nội có đầy đủ thông tin về giá, diện tích, quận, số phòng ngủ.
- Nguồn dữ liệu có khả năng crawling được: mức độ Dễ đến Trung bình.
- Xác định sơ bộ các đặc tính dữ liệu (features) mà nguồn dữ liệu cần có (vd: đặc tính tối thiểu phải có giá, diện tích, quận, số phòng ngủ,...).

### 2.2 Đánh giá và thử nghiệm để chọn nguồn crawling dữ liệu
- **Nguồn tham khảo:** 2 trang lớn nhất tại VN (batdongsan.com.vn, nhatot.com), các trang khuyến nghị khác (meeyland.com, homedy.com, alonhadat.com.vn).
- Lựa chọn nguồn crawling dữ liệu để thử nghiệm và đánh giá.
- Lựa chọn phương pháp crawling dữ liệu (vd: BeautifulSoup + requests, requests → JSON trực tiếp,...).
- Đánh giá độ khó khi crawling dữ liệu (Trung Bình, Dễ, Khó).
- Thực hiện crawling dữ liệu.
- Đánh giá khối lượng dữ liệu, chất lượng dữ liệu, số lượng đặc tính dữ liệu (features) sau khi crawling dữ liệu.
*(Các bước trên có thể thực hiện lặp đi lặp lại cho đến khi xác định được nguồn dữ liệu tốt nhất cho Bước 2.3)*

### 2.3 Thống nhất nguồn dữ liệu và các đặc tính dữ liệu (features) cần có
Sau khi thử nghiệm và đánh giá ở Bước 2.2, Bước 2.3 đã có đủ thông tin để quyết định:
- Nguồn dữ liệu cần lấy cho bài toán.
- Khối lượng dữ liệu cần có.
- Các đặc tính dữ liệu cần có (features).


## Phần III: Data Pre-processing & Transformation (Bao gồm những không giới hạn những công việc bên dưới)
**Mục tiêu:** 
- Demonstrate appropriate data preparation techniques to improve data quality and support effective data mining.
- Explain why each step is necessary and how it affects the mining results.

### 3.1 Handling missing values (Xử lý giá trị bị thiếu)
- Đảm bảo không có ô trống (NaN) trong dataset trước khi đưa vào model và giữ lại tối đa số mẫu để train mà không mất thông tin.
- K-Means không tính được khoảng cách khi có NaN, còn LightGBM nếu để xử lý tự động có thể không phù hợp với đặc thù BĐS.

### 3.2 Detecting and treating outliers (Phát hiện và xử lý ngoại lệ)
- Loại bỏ hoặc giới hạn ảnh hưởng của các outliers — đặc biệt quan trọng với dữ liệu BĐS vì tồn tại nhiều "giá ảo" (tin đăng giá quá cao để đàm phán hoặc tin nhập sai đơn vị).
- K-Means đặc biệt nhạy với outlier vì centroid bị kéo lệch, khiến phân khúc thị trường không phản ánh thực tế.

### 3.3 Data cleaning and noise reduction (Làm sạch dữ liệu và giảm nhiễu)
- Chuẩn hoá định dạng và nội dung dữ liệu thô từ nhiều nguồn crawl khác nhau về một format nhất quán — vì dữ liệu BĐS được nhập tay bởi nhiều người và có format rất lộn xộn.
- Ví dụ: "Quận Cầu Giấy" và "Q.CG" là cùng một quận nhưng model sẽ hiểu là hai category khác nhau nếu không làm sạch.

### 3.4 Feature transformation or discretization (Biến đổi và rời rạc hoá đặc trưng)
- Biến đổi các features về dạng phù hợp với thuật toán — giúp model học được pattern tốt hơn, đặc biệt là xử lý phân phối lệch của giá BĐS và tạo ra các features có ý nghĩa kinh doanh rõ ràng hơn.
- Log-transform giá là bước quan trọng nhất, giúp LightGBM dự đoán đều chính xác ở cả phân khúc bình dân lẫn cao cấp.
- StandardScaler bắt buộc trước K-Means.

### 3.5 Data aggregation or transaction construction (Tổng hợp và tái cấu trúc dữ liệu)
- Tạo ra các features tổng hợp ở cấp độ cao hơn (quận, dự án, phân khúc), mục tiêu là tạo thêm context thị trường cho từng căn hộ.
- Ví dụ: Biết giá một căn hộ là 80 triệu/m² chưa đủ — cần biết giá trung bình quận đó là bao nhiêu để hiểu căn hộ đó đang ở vị trí nào trong thị trường.

### 3.6 Encoding categorical variables (Mã hoá biến phân loại)
- Chuyển đổi các features dạng text/category sang dạng số để K-Means và LightGBM có thể xử lý được — trong khi vẫn bảo toàn ý nghĩa thống kê của từng category.


## Phần IV: Exploratory Data Analysis & Descriptive Mining (Bao gồm những không giới hạn những phân tích bên dưới)
**Mục tiêu:** 
- Conduct an in-depth exploratory analysis to understand the structure and characteristics of the data.
- This section should focus on discovering patterns and relationships, not just preparing data for modeling.
*(Đi sâu khám phá cấu trúc và đặc điểm của dữ liệu — không phải để chuẩn bị cho model mà là để phát hiện pattern và mối quan hệ ẩn ngay trong dữ liệu)*

### 4.1 Distribution analysis and summary statistics (Hiểu phân phối và thống kê tổng quát)
- Phân tích các tham số mô tả (mean, median, std, skewness, kurtosis) cho từng feature — đặc biệt là biến target giá/m².
- Phát hiện xem phân phối giá lệch về phía nào, khoảng giá phổ biến nhất là bao nhiêu, và các feature nào có biến động lớn.

### 4.2 Group-based comparisons (So sánh theo nhóm)
- Phát hiện sự khác biệt có ý nghĩa về giá giữa các nhóm theo vị trí, đặc điểm vật lý và chất lượng căn hộ — từ đó xác nhận rằng thị trường thực sự có cấu trúc phân khúc rõ ràng hay không?

### 4.3 Behavioral or usage pattern exploration (Khám phá hành vi và pattern sử dụng)
- Phát hiện các mối quan hệ phi tuyến và pattern phức tạp hơn giữa features và giá — những điều không thể thấy qua thống kê đơn thuần mà cần quan sát hành vi thực tế của thị trường.

### 4.4 Preliminary clustering or visualization (Phân cụm sơ bộ và trực quan hoá)
- Trực quan hoá cấu trúc tổng thể của dữ liệu trong không gian đa chiều — kiểm tra xem liệu dữ liệu có tự nhiên hình thành các nhóm tách biệt không, làm cơ sở cho quyết định chọn K trong K-Means ở Bước 5.

### 4.5 Identification of unusual or interesting trends (Xác định xu hướng của giá nhà đất thông qua dữ liệu)
- Chủ động tìm kiếm các xu hướng đi ngược kỳ vọng hoặc bất thường trong dữ liệu — những điều chỉ phân tích dữ liệu mới phát hiện được, không phải kiến thức có sẵn.
- Đây là phần tạo ra giá trị khám phá (Knowledge Discovery) trong Data Mining.

### 4.6 Summarize key findings that guide the choice of data mining techniques (Tổng kết phát hiện chính)
- Đây là phần quan trọng nhất trong Bước IV. Tổng hợp tất cả phát hiện từ EDA (các bước khai phá dữ liệu bên trên) thành luận điểm có căn cứ, giải thích tại sao chọn K-Means + LightGBM và tại sao chọn các features cụ thể.


## Phần V: Data Mining Methods & Pattern Discovery
**Mục tiêu:**
- Apply at least two different data mining techniques, with at least one unsupervised or pattern-based method (Clustering, Regression,...).

**Yêu cầu cho mỗi phương pháp (Method requirements):**
- Explain why the method was chosen.
- Describe the core idea of the algorithm at a conceptual level.
- Explain parameter selection and tuning.
- Present the discovered patterns, clusters, or rules.
- The emphasis should be on interpretation and insight, not algorithmic complexity.

### 5.1 K-Means Clustering (Unsupervised - theo yêu cầu trong đề cương)
- Phân nhóm toàn bộ căn hộ thành các cluster tự nhiên không cần nhãn sẵn — nhằm khám phá cấu trúc phân khúc thực của thị trường chung cư Hà Nội.
- Trả lời câu hỏi: *"Thị trường đang chia thành bao nhiêu nhóm? Mỗi nhóm có đặc điểm gì?"*

### 5.2 LightGBM Regression (Supervised — dự đoán giá + phân tích yếu tố ảnh hưởng)
- Xây dựng mô hình dự đoán giá/m² và quan trọng hơn là phân tích Feature Importance + SHAP values để định lượng và giải thích mức độ đóng góp của từng yếu tố vào giá căn hộ trong từng phân khúc.
- Trả lời câu hỏi: *"Yếu tố nào thực sự quyết định giá, và khác nhau thế nào giữa các phân khúc?"*


## Phần VI: Evaluation & Interpretation of Results
**Mục tiêu:**
- Evaluate the quality and usefulness of the discovered patterns using appropriate criteria (Interpretability and clarity, Cohesion and separation for clustering, etc.).
- Discuss the strengths and weaknesses of each data mining approach in terms of: Insight quality, Scalability, Interpretability, Practical usefulness.
- Đánh giá hai chiều: 
  (1) Chất lượng kỹ thuật của mô hình. 
  (2) Giá trị thực tế của insight khám phá được. 
  (3) Thảo luận điểm mạnh và yếu của từng phương pháp để hội đồng hiểu nhóm đã tư duy phản biện về kết quả, không chỉ chạy code và báo cáo số.

### 6.1 Đánh giá chất lượng K-Means Clustering
- Mục đích: Xác nhận rằng các cluster được tìm thấy là thực sự có ý nghĩa — không chỉ tốt về mặt toán học mà còn phản ánh đúng cấu trúc phân khúc thực của thị trường chung cư Hà Nội.

### 6.2 Đánh giá LightGBM Regression
- Mục đích: Xác nhận model dự đoán đủ chính xác để tin tưởng, sau đó tập trung đánh giá chất lượng insight từ Feature Importance và SHAP — vì đây mới là giá trị cốt lõi của LightGBM trong DAM501, không phải con số RMSE.

### 6.3 Thảo luận điểm mạnh và hạn chế từng phương pháp
- Mục đích: Thể hiện tư duy phản biện — nhóm không chỉ biết chạy thuật toán mà còn hiểu rõ giới hạn và điều kiện áp dụng của từng phương pháp.

### 6.4 So sánh model toàn dataset vs model theo từng cluster (Optional)
- Mục đích: Thể hiện tư duy phản biện, giúp tìm ra cách tiếp cận tốt nhất trong việc kết hợp Clustering và Regression.


## Phần VII: Business Insights & Recommendations
**Mục tiêu:** 
- Translate the data mining results into actionable business insights.
- Provide concrete recommendations.

### 7.1 Translate the data mining results into actionable business insights
- What did the business learn from the data?
- Which patterns are most valuable?
- How can these insights support real-world decisions?

### 7.2 Provide concrete recommendations
- Customer segmentation strategies.
- Product bundling or cross-selling opportunities.
- Risk or anomaly monitoring mechanisms.
- Policy or operational improvements.


## Phần VIII: (Bonus) Advanced Techniques
**Mục tiêu:** 
- Apply advanced techniques to enhance insight discovery.

### 8.1 Apply advanced techniques to enhance insight discovery
- Ví dụ: Feature engineering for better pattern discovery, Dimensionality reduction (e.g., PCA) for structure exploration, Ensemble or hybrid mining approaches, Comparative analysis across different subsets of data.
- Discuss how these techniques improve understanding rather than just performance.
- Có thể nghiên cứu để làm thêm một trong những giải pháp bên dưới:
  1. PCA — Giảm chiều để trực quan hoá cluster
  2. Anomaly Detection — Phát hiện tin đăng bất thường
  3. Feature Engineering nâng cao
