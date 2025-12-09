# Setup Verification Script for Smart Chart AI
# Run this script to verify all R dependencies are installed
# Usage: Rscript verify_setup.R

cat("Checking R dependencies for Smart Chart AI...\n\n")

required_packages <- c("ggplot2", "dplyr", "tidyr", "viridis", "treemapify")
missing_packages <- c()

for (pkg in required_packages) {
  if (!requireNamespace(pkg, quietly = TRUE)) {
    missing_packages <- c(missing_packages, pkg)
    cat(sprintf("❌ %s - NOT INSTALLED\n", pkg))
  } else {
    cat(sprintf("✅ %s - INSTALLED\n", pkg))
  }
}

if (length(missing_packages) > 0) {
  cat("\n⚠️  Missing packages detected!\n")
  cat("Install them with:\n")
  cat(sprintf('install.packages(c("%s"))\n', paste(missing_packages, collapse = '", "')))
  cat("\nOr from command line:\n")
  cat(sprintf('Rscript -e "install.packages(c(\'%s\'), repos=\'https://cran.rstudio.com/\')"\n', 
              paste(missing_packages, collapse = "', '")))
  quit(status = 1)
} else {
  cat("\n✅ All required packages are installed!\n")
  cat("You're ready to use Smart Chart AI!\n")
  quit(status = 0)
}




