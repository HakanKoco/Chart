# Google Antigravity Logic - Grafik Oluşturma Scripti
# Bu script, CSV verilerinden 10 farklı grafik türü oluşturmak için ggplot2 kullanır
# Kullanım: Rscript charts.R <csv_dosya_adı>
# Not: "Antigravity Logic" karmaşıklığın ağırlığını kaldıran, veri analizini kolaylaştıran bir yaklaşımı temsil eder

# Load required libraries
library(ggplot2)
library(dplyr)
library(tidyr)
library(viridis)
library(treemapify)

# Get command-line arguments
args <- commandArgs(trailingOnly = TRUE)
if (length(args) == 0) {
  stop("Lütfen bir CSV dosya adı argümanı olarak verin")
}
csv_filename <- args[1]

# Create plots directory if it doesn't exist
if (!dir.exists("plots")) {
  dir.create("plots")
}

# Read CSV file
if (!file.exists(csv_filename)) {
  stop(paste("Dosya bulunamadı:", csv_filename))
}
df <- read.csv(csv_filename, stringsAsFactors = FALSE)

# Get numeric and categorical columns
num_cols <- names(df)[sapply(df, is.numeric)]
cat_cols <- names(df)[sapply(df, function(x) is.character(x) || is.factor(x))]

# Ensure we have at least some numeric columns
if (length(num_cols) == 0) {
  stop("CSV dosyasında sayısal sütun bulunamadı")
}

# If no categorical columns, create a dummy one
if (length(cat_cols) == 0) {
  df$Category <- "All"
  cat_cols <- "Category"
}

# Chart 1: Histogram
if (length(num_cols) >= 1) {
  png("plots/01_histogram.png", width = 800, height = 600)
  p <- ggplot(df, aes_string(x = num_cols[1])) +
    geom_histogram(bins = 30, fill = "steelblue", color = "white", alpha = 0.7) +
    labs(title = "Histogram", x = num_cols[1], y = "Frekans") +
    theme_minimal()
  print(p)
  dev.off()
}

# Chart 2: Density Plot
if (length(num_cols) >= 1) {
  png("plots/02_density.png", width = 800, height = 600)
  p <- ggplot(df, aes_string(x = num_cols[1])) +
    geom_density(fill = "coral", alpha = 0.6, color = "darkred") +
    labs(title = "Yoğunluk Grafiği", x = num_cols[1], y = "Yoğunluk") +
    theme_minimal()
  print(p)
  dev.off()
}

# Chart 3: Box Plot
if (length(num_cols) >= 1) {
  png("plots/03_boxplot.png", width = 800, height = 600)
  if (length(cat_cols) >= 1 && length(num_cols) >= 1) {
    p <- ggplot(df, aes_string(x = cat_cols[1], y = num_cols[1], fill = cat_cols[1])) +
      geom_boxplot(alpha = 0.7) +
      labs(title = "Kutu Grafiği", x = cat_cols[1], y = num_cols[1]) +
      theme_minimal() +
      theme(legend.position = "none")
  } else {
    p <- ggplot(df, aes_string(y = num_cols[1])) +
      geom_boxplot(fill = "lightgreen", alpha = 0.7) +
      labs(title = "Kutu Grafiği", y = num_cols[1]) +
      theme_minimal()
  }
  print(p)
  dev.off()
}

# Chart 4: Violin Plot
if (length(num_cols) >= 1) {
  png("plots/04_violin.png", width = 800, height = 600)
  if (length(cat_cols) >= 1 && length(num_cols) >= 1) {
    p <- ggplot(df, aes_string(x = cat_cols[1], y = num_cols[1], fill = cat_cols[1])) +
      geom_violin(alpha = 0.7) +
      geom_boxplot(width = 0.1, fill = "white", alpha = 0.5) +
      labs(title = "Keman Grafiği", x = cat_cols[1], y = num_cols[1]) +
      theme_minimal() +
      theme(legend.position = "none")
  } else {
    p <- ggplot(df, aes_string(x = 1, y = num_cols[1])) +
      geom_violin(fill = "purple", alpha = 0.7) +
      labs(title = "Keman Grafiği", y = num_cols[1]) +
      theme_minimal() +
      theme(axis.text.x = element_blank(), axis.ticks.x = element_blank())
  }
  print(p)
  dev.off()
}

# Chart 5: Scatter Plot
if (length(num_cols) >= 2) {
  png("plots/05_scatter.png", width = 800, height = 600)
  p <- ggplot(df, aes_string(x = num_cols[1], y = num_cols[2])) +
    geom_point(alpha = 0.6, color = "darkblue", size = 2) +
    geom_smooth(method = "lm", se = TRUE, color = "red", linetype = "dashed") +
    labs(title = "Dağılım Grafiği", x = num_cols[1], y = num_cols[2]) +
    theme_minimal()
  print(p)
  dev.off()
}

# Chart 6: Bubble Plot (Scatter with size mapping)
if (length(num_cols) >= 3) {
  png("plots/06_bubble.png", width = 800, height = 600)
  p <- ggplot(df, aes_string(x = num_cols[1], y = num_cols[2], size = num_cols[3])) +
    geom_point(alpha = 0.6, color = "darkgreen") +
    scale_size_continuous(range = c(1, 10)) +
    labs(title = "Baloncuk Grafiği", x = num_cols[1], y = num_cols[2], size = num_cols[3]) +
    theme_minimal()
  print(p)
  dev.off()
} else if (length(num_cols) >= 2) {
  # Fallback: use first numeric column for size
  png("plots/06_bubble.png", width = 800, height = 600)
  p <- ggplot(df, aes_string(x = num_cols[1], y = num_cols[2], size = num_cols[1])) +
    geom_point(alpha = 0.6, color = "darkgreen") +
    scale_size_continuous(range = c(1, 10)) +
    labs(title = "Baloncuk Grafiği", x = num_cols[1], y = num_cols[2]) +
    theme_minimal()
  print(p)
  dev.off()
}

# Chart 7: Heatmap (Correlation Matrix)
if (length(num_cols) >= 2) {
  png("plots/07_heatmap.png", width = 800, height = 600)
  corr_data <- cor(df[num_cols], use = "complete.obs")
  corr_df <- as.data.frame(as.table(corr_data))
  names(corr_df) <- c("Var1", "Var2", "Correlation")
  p <- ggplot(corr_df, aes(x = Var1, y = Var2, fill = Correlation)) +
    geom_tile(color = "white") +
    scale_fill_gradient2(low = "blue", high = "red", mid = "white", midpoint = 0) +
    labs(title = "Korelasyon Isı Haritası", x = "", y = "") +
    theme_minimal() +
    theme(axis.text.x = element_text(angle = 45, hjust = 1))
  print(p)
  dev.off()
}

# Chart 8: Line Chart
if (length(num_cols) >= 1) {
  png("plots/08_line.png", width = 800, height = 600)
  df_line <- df
  df_line$Index <- 1:nrow(df_line)
  if (length(num_cols) >= 2) {
    df_line_long <- df_line %>%
      select(Index, num_cols[1:min(3, length(num_cols))]) %>%
      pivot_longer(cols = -Index, names_to = "Variable", values_to = "Value")
    p <- ggplot(df_line_long, aes(x = Index, y = Value, color = Variable)) +
      geom_line(size = 1) +
      labs(title = "Çizgi Grafiği", x = "İndeks", y = "Değer") +
      theme_minimal()
  } else {
    p <- ggplot(df_line, aes(x = Index, y = .data[[num_cols[1]]])) +
      geom_line(color = "steelblue", size = 1) +
      labs(title = "Çizgi Grafiği", x = "İndeks", y = num_cols[1]) +
      theme_minimal()
  }
  print(p)
  dev.off()
}

# Chart 9: Bar Chart
if (length(cat_cols) >= 1 && length(num_cols) >= 1) {
  png("plots/09_bar.png", width = 800, height = 600)
  # Aggregate data for bar chart
  bar_data <- df %>%
    group_by(.data[[cat_cols[1]]]) %>%
    summarise(Value = mean(.data[[num_cols[1]]], na.rm = TRUE), .groups = "drop")
  p <- ggplot(bar_data, aes_string(x = cat_cols[1], y = "Value", fill = cat_cols[1])) +
    geom_bar(stat = "identity", alpha = 0.8) +
    labs(title = "Sütun Grafiği", x = cat_cols[1], y = paste("Ortalama", num_cols[1])) +
    theme_minimal() +
    theme(axis.text.x = element_text(angle = 45, hjust = 1), legend.position = "none")
  print(p)
  dev.off()
} else if (length(num_cols) >= 1) {
  # Fallback: histogram-style bar chart
  png("plots/09_bar.png", width = 800, height = 600)
  p <- ggplot(df, aes_string(x = num_cols[1])) +
    geom_bar(stat = "count", fill = "orange", alpha = 0.7) +
    labs(title = "Sütun Grafiği", x = num_cols[1], y = "Sayı") +
    theme_minimal()
  print(p)
  dev.off()
}

# Chart 10: Treemap (or Polar if treemap not suitable)
if (length(cat_cols) >= 1 && length(num_cols) >= 1) {
  png("plots/10_treemap.png", width = 800, height = 600)
  # Prepare data for treemap
  treemap_data <- df %>%
    group_by(.data[[cat_cols[1]]]) %>%
    summarise(Value = sum(.data[[num_cols[1]]], na.rm = TRUE), .groups = "drop") %>%
    top_n(10, Value)  # Limit to top 10 for readability
  
  if (nrow(treemap_data) > 0) {
    p <- ggplot(treemap_data, aes(area = Value, fill = Value, label = .data[[cat_cols[1]]])) +
      geom_treemap() +
      geom_treemap_text(color = "white", place = "centre", grow = TRUE) +
      scale_fill_viridis_c() +
      labs(title = "Ağaç Haritası") +
      theme_minimal() +
      theme(legend.position = "none")
    print(p)
    dev.off()
  } else {
    # Fallback to polar bar chart
    png("plots/10_treemap.png", width = 800, height = 600)
    bar_data <- df %>%
      group_by(.data[[cat_cols[1]]]) %>%
      summarise(Value = mean(.data[[num_cols[1]]], na.rm = TRUE), .groups = "drop") %>%
      top_n(8, Value)
    p <- ggplot(bar_data, aes_string(x = cat_cols[1], y = "Value", fill = cat_cols[1])) +
      geom_bar(stat = "identity", alpha = 0.8) +
      coord_polar() +
      labs(title = "Kutupsal Sütun Grafiği", x = "", y = "") +
      theme_minimal() +
      theme(legend.position = "none", axis.text.x = element_text(angle = 0))
    print(p)
    dev.off()
  }
} else {
  # Fallback: Simple polar chart
  png("plots/10_treemap.png", width = 800, height = 600)
  df_polar <- df[1:min(8, nrow(df)), ]
  df_polar$Index <- 1:nrow(df_polar)
  p <- ggplot(df_polar, aes(x = factor(Index), y = .data[[num_cols[1]]], fill = factor(Index))) +
    geom_bar(stat = "identity", alpha = 0.8) +
    coord_polar() +
    labs(title = "Kutupsal Grafik", x = "", y = "") +
    theme_minimal() +
    theme(legend.position = "none")
  print(p)
  dev.off()
}

cat("Tüm grafikler plots/ dizininde başarıyla oluşturuldu!\n")


