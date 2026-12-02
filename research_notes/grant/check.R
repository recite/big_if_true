# Run from this directory with Rscript check.R. Supply a download directory as
# the first argument to reuse the two pinned public inputs.
args <- commandArgs(trailingOnly = TRUE)
folder <- if (length(args)) args[1] else tempdir()
input <- function(file, url) {
    path <- file.path(folder, file)
    if (!file.exists(path)) download.file(url, path, mode = "wb", quiet = TRUE)
    path
}
base <- "https://raw.githubusercontent.com/"
orders_url <- paste0(base, "sheridanlgrant/targetedordertest/",
                     "5da15067acbb4d5d5ed128b94874819c8cdabfa6/data/railroadcommissioner.rda")
returns_url <- paste0(base, "openelections/openelections-data-tx/",
                      "4ca4f24333d40c39ffb510b1c816f65d72375915/2014/20140304__tx__primary__county.csv")
load(input("railroadcommissioner.rda", orders_url))
votes <- read.csv(input("texas.csv", returns_url))
votes <- subset(votes, office == "Railroad Commissioner" & party == "REP")
votes$votes <- as.numeric(gsub(",", "", votes$votes, fixed = TRUE))
stopifnot(!anyNA(votes$votes))
votes$surname <- sub(".* ", "", votes$candidate)
orders <- railroadcommissioner[complete.cases(railroadcommissioner), ]
candidates <- names(orders)[-1]
ranks <- as.matrix(orders[candidates])
stopifnot(all(apply(ranks, 1, function(x) identical(sort(as.integer(x)), 1:4))))
counts <- xtabs(votes ~ county + surname, votes)
stopifnot(all(candidates %in% colnames(counts)))
key <- function(x) gsub("[^A-Z]", "", toupper(x))
idx <- match(key(orders$County), key(rownames(counts)))
stopifnot(!anyNA(idx), !anyDuplicated(idx))
counts <- counts[idx, candidates, drop = FALSE]
stopifnot(all(rowSums(counts) > 0))
share <- 100 * counts / rowSums(counts)
# One observation per county. Candidate indicators remove differences in
# underlying popularity between whoever drew first and whoever drew last.
contrast <- (ranks == 1) - (ranks == 4)
y <- rowSums(share * contrast)
X <- cbind(intercept = 1, contrast[, -1])
fit <- lm.fit(X, y)
a <- solve(crossprod(X), t(X))
leverage <- rowSums(X * t(a))
se <- function(residual) sqrt(sum(a[1, ]^2 * residual^2 / (1 - leverage)))
beta <- fit$coefficients[1]
tobs <- beta / se(fit$residuals)
# Impose a zero first-last effect. Each Rademacher sign multiplies the
# residual for a whole county. Studentize every bootstrap draw with HC2.
X0 <- X[, -1]
null <- lm.fit(X0, y)
h0 <- rowSums(X0 * t(solve(crossprod(X0), t(X0))))
set.seed(1416)
B <- 9999
extreme <- replicate(B, {
    yb <- null$fitted.values + null$residuals / sqrt(1 - h0) *
        sample(c(-1, 1), length(y), replace = TRUE)
    b <- lm.fit(X, yb)
    abs(b$coefficients[1] / se(b$residuals)) >= abs(tobs)
})
# Under exchangeability of county orderings, reassign complete observed
# permutations across counties. This preserves each candidate's rank counts.
rand <- replicate(B, {
    j <- sample.int(nrow(orders))
    z <- contrast[j, , drop = FALSE]
    abs(lm.fit(X[j, , drop = FALSE], rowSums(share * z))$coefficients[1]) >= abs(beta)
})
loo <- vapply(seq_along(y), function(i) lm.fit(X[-i, ], y[-i])$coefficients[1], 0.0)
print(c(counties = nrow(orders), first_minus_last_pp = unname(beta),
        HC2_SE = se(fit$residuals), wild_p = (1 + sum(extreme)) / (1 + B),
        permutation_p = (1 + sum(rand)) / (1 + B),
        leave_one_out_min = min(loo), leave_one_out_max = max(loo)))
