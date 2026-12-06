# Independent implementation of Mallalieu et al., Nature Communications
# doi:10.1038/s41467-026-78654-y, Fig. 1 and Fig. 4a / Supplementary Table 4.
# Model and preprocessing reference: doi:10.5281/zenodo.22738485 v1.0.1.
# Usage: Rscript refit.R [path/to/global_glacier_terminus_dynamics.csv]
# No extra R packages. With no argument the public CSV is downloaded temporarily.
args <- commandArgs(trailingOnly=TRUE)
if (length(args)) {
  path <- args[1]
} else {
  path <- tempfile(fileext=".csv")
  options(timeout=1200)
  download.file("https://zenodo.org/api/records/22712528/files/global_glacier_terminus_dynamics.csv/content",
                path, mode="wb", quiet=TRUE)
}
stopifnot(unname(tools::md5sum(path))=="6f68059b95bf4200ebd154d92f9ff98a")
raw <- read.csv(path, stringsAsFactors=FALSE)
# Fig. 1 uses the entire inventory before the velocity exclusions.
stopifnot(nrow(raw)==216502, !anyDuplicated(raw$rgi.id))
g <- factor(raw$glacier.term.type.july2025,levels=c("land","lake","marine","shelf"))
stopifnot(!anyNA(g))
shares <- function(x) {
  totals <- tapply(x,g,sum,na.rm=TRUE)
  100*totals/sum(totals)
}
fig1 <- cbind(count=shares(rep(1,nrow(raw))),area=shares(raw$glacier.area),
              mass=shares(raw$dmdt.2000.2019))
print(table(g))
print(fig1)
paper <- cbind(c(96.8,1.6,1.5,.1),c(46.2,11.5,31,11.3),c(49.4,24,22.8,3.9))
# Report direct rounding and a separate two-stage decimal half-up check.
# These are distinct comparisons. Do not hide the two direct mismatches.
direct <- round(fig1,1)
# The original script also rounds area and annual mass totals before division.
publishedShare <- function(x) {
  a <- round(tapply(x,g,sum,na.rm=TRUE),2)
  round(100*a/sum(a),2)
}
intermediate <- cbind(round(fig1[,1],2),publishedShare(raw$glacier.area),
                      publishedShare(raw$dmdt.2000.2019))
print(intermediate)
twostage <- floor(intermediate*10+0.5+1e-10)/10
print(direct-paper)
print(twostage-paper)
stopifnot(all(direct[,1:2]==paper[,1:2]),sum(direct!=paper)==2,
          all(twostage==paper))
# The paper excludes glaciers with fewer than three valid pixels for
# the relevant fields. Their counts are absent in this particular release.
stopifnot(!any(c("glacier.vel.count","glacier.thick.count") %in% names(raw)))
d <- subset(raw, !((!is.na(glacier.status) & glacier.status!=0) |
                   glacier.connect %in% 2 | glacier.surging %in% 1:3 |
                   glacier.type %in% "volcanic glacier"))
d$glacier.zmed[d$glacier.zmed<0] <- NA
d$glacier.slope[d$glacier.slope<0] <- NA
h <- d$glacier.thick.median
h[h<.001] <- NA
# The released CSV has no separate pixel count fields. No additional pixel
# masks can be applied. Match the published Box-Cox grid and spline search.
logh <- log(na.omit(h))
logh <- logh-mean(logh)
grid <- seq(-2,2,.1)
score <- vapply(grid,function(a) {
  w <- if(abs(a)<1e-8) logh else expm1(a*logh)/a
  -length(w)*log(sum((w-mean(w))^2))/2
},numeric(1))
curveBC <- spline(grid,score,n=100)
lambda <- curveBC$x[which.max(curveBC$y)]
bc <- if(abs(lambda)<1e-8) log(h) else expm1(lambda*log(h))/lambda
pc <- function(a,b) {
  x <- cbind(a,b)
  ok <- complete.cases(x)
  y <- rep(NA_real_,nrow(x))
  y[ok] <- prcomp(x[ok,],scale.=TRUE)$x[,1]
  y
}
climate <- pc(d$temp.1991.2020,log10(d$precip.1991.2020))
shape <- pc(bc,d$glacier.slope)
z <- na.omit(data.frame(type=factor(d$glacier.term.type.july2025,
                                    levels=c("land","lake","marine")),
                        climate,shape,elevation=d$glacier.zmed,
                        region=d$o1.region,v=d$glacier.vel.median))
stopifnot(all(z$v>0))
X <- model.matrix(~type+climate+shape+scale(elevation),z)
A <- cbind(X,y=log10(z$v))
# V/sigma^2 = I + r ZZ', Z the region indicators. Each block inverse
# subtracts r/(1+n_g*r) times the all-ones matrix. Work on sufficient
# statistics so optimization never forms an n by n covariance matrix.
S <- rowsum(A,z$region)
ng <- S[,1]
G <- crossprod(A)
k <- ncol(X)
df <- nrow(X)-k
fit <- function(logr,details=FALSE) {
  r <- exp(logr)
  B <- G-crossprod(S,S*(r/(1+ng*r)))
  H <- B[1:k,1:k]
  h <- B[1:k,k+1]
  beta <- solve(H,h)
  s2 <- as.numeric((B[k+1,k+1]-crossprod(h,beta))/df)
  if(details) return(list(beta=beta,cov=s2*solve(H),r=r))
  sum(log1p(ng*r))+as.numeric(determinant(H)$modulus)+df*log(s2)
}
model <- fit(optimize(fit,c(-20,12),tol=1e-9)$minimum,TRUE)
C <- matrix(0,3,k,dimnames=list(c("lake/land","marine/land","marine/lake"),colnames(X)))
C[,c("typelake","typemarine")] <- rbind(c(1,0),c(0,1),c(-1,1))
b <- as.vector(C%*%model$beta)
se <- sqrt(diag(C%*%model$cov%*%t(C)))
cat("Inventory rows",nrow(raw),"model rows",nrow(X),"regions",length(ng),
    "lambda",lambda,"variance ratio",model$r,"\n")
# Conditional geometric means. Wald intervals are independent calculations.
print(data.frame(log10=b,se,ratio=10^b,lower=10^(b-1.96*se),upper=10^(b+1.96*se)))
cat("Velocity present before model complete-case restriction:",sum(!is.na(d$glacier.vel.median)),
    "(paper after its screening: 181603)\n")
delta <- b[1:2]-c(.042,.158)
cat("Fig. 4a log10 differences (refit minus printed):",delta,"\n")
cat("Match at printed precision:",all(abs(delta)<.0005),"\n")
# Regression test for THIS released input and explicitly incomplete mask.
stopifnot(nrow(X)==183742, max(abs(b[1:2]-c(.03688099,.16331009)))<1e-6)
if (requireNamespace("nlme",quietly=TRUE)) {
  z$altitude <- as.numeric(scale(z$elevation))
  other <- nlme::lme(log10(v)~type+climate+shape+altitude,random=~1|region,data=z,method="REML")
  diff <- max(abs(nlme::fixef(other)-model$beta))
  cat("Independent nlme cross-check, max coefficient difference:",diff,"\n")
  stopifnot(diff<1e-5)
}
