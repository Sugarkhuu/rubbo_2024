# Aggregate Chile CdeR 2023 12x12 (basic prices) to 3 sectors and print model primitives.
use strict; local $/;
my $d = shift;
open my $f, '<:raw', "$d/xl/sharedStrings.xml" or die; my $ss = <$f>; close $f;
my @s; while ($ss =~ /<si>(.*?)<\/si>/sg) { my $x = $1; push @s, join '', ($x =~ /<t[^>]*>([^<]*)<\/t>/g); }
sub sheet { my $n = shift; open my $g, '<:raw', "$d/xl/worksheets/sheet$n.xml" or die; my $x = <$g>; close $g; my %c;
  while ($x =~ /<c r="([A-Z]+)(\d+)"([^>]*?)(?:\/>|>(.*?)<\/c>)/sg) { my ($col,$row,$attr,$in)=($1,$2,$3,$4//''); my ($v)=($in =~ /<v>([^<]*)<\/v>/); next unless defined $v; $v = $s[$v] if $attr =~ /t="s"/; $c{"$col$row"} = $v; } return \%c; }
my @L = ('A'..'Z');
sub colof { my $k = shift; return $L[$k]; }   # 0-based index -> letter
my %map = (1=>0,2=>0,3=>1,4=>1,5=>1,6=>2,7=>2,8=>2,9=>2,10=>2,11=>2,12=>2);
my $dom = sheet(21); my $imp = sheet(23); my $fn = sheet(22); my $fi = sheet(24); my $va = sheet(25);
my (@D,@M,@Y,@V,@hhN,@hhI,@ex); my ($m13int,$hh13N,$hh13I)=(0,0,0);
for my $a (1..12) { my $A = $map{$a}; my $c = colof(1+$a);   # activity a in column C.. (index 2)
  for my $p (1..13) { my $r = 13+$p; my $dv = $dom->{"$c$r"}//0; my $iv = $imp->{"$c$r"}//0;
    if ($p<=12) { $D[$map{$p}][$A] += $dv; } else { $m13int += $iv; }
    $M[$A] += $iv; }   # all imported inputs incl. product 13
  my $cv = colof(2+$a); $V[$A] += $va->{"${cv}16"}; $Y[$A] += $va->{"${cv}14"} + $va->{"${cv}16"}; }
for my $p (1..13) { my $r = 15+$p; my $P = $p<=12 ? $map{$p} : -1;
  if ($P>=0) { $hhN[$P] += $fn->{"E$r"}//0; $hhI[$P] += $fi->{"E$r"}//0; $ex[$P] += $fn->{"J$r"}//0; } else { $hh13N += $fn->{"E$r"}//0; $hh13I += $fi->{"E$r"}//0; } }
my @nm = ('Resource','Manuf','Services');
printf "gross output: %s\n", join ' ', map { sprintf '%.0f', $_ } @Y;
for my $i (0..2) { my @oh = map { $D[$_][$i]/$Y[$i] } 0..2; my $of = $M[$i]/$Y[$i]; my $al = $V[$i]/$Y[$i]; my $sum = $al+$of+$oh[0]+$oh[1]+$oh[2];
  printf "%-9s raw sum %.4f | alpha %.4f OF %.4f OH %.4f %.4f %.4f (renormalized: alpha %.4f OF %.4f OH %.4f %.4f %.4f) export/Y %.4f\n", $nm[$i], $sum, $al, $of, @oh, $al/$sum, $of/$sum, map({$_/$sum} @oh), $ex[$i]/$Y[$i]; }
my $tN = $hhN[0]+$hhN[1]+$hhN[2]; my $tI = $hhI[0]+$hhI[1]+$hhI[2];
printf "betaH (domestic HH cons shares, products 1-12): %.4f %.4f %.4f\n", map { $_/$tN } @hhN;
printf "HH consumption: domestic 1-12 %.0f, imported 1-12 %.0f, product13 dom %.0f imp %.0f\n", $tN, $tI, $hh13N, $hh13I;
printf "imported HH consumption share: excl. product 13 %.4f ; incl. %.4f\n", $tI/($tN+$tI), ($tI+$hh13I)/($tN+$tI+$hh13N+$hh13I);
printf "imported HH cons by product group: %.0f %.0f %.0f\n", @hhI;
printf "imported intermediate of product 13: %.0f\n", $m13int;
