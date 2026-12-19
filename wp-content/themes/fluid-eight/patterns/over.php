<?php
/**
 * Title: Over Fluid Eight
 * Slug: fluid-eight/over
 * Categories: fluid-eight
 */
?>
<!-- wp:group {"tagName":"section","align":"full","anchor":"over-mij","style":{"spacing":{"padding":{"top":"var:preset|spacing|60","bottom":"var:preset|spacing|60"}},"border":{"top":{"color":"var:preset|color|line","width":"1px"}}},"layout":{"type":"constrained","contentSize":"52rem"}} -->
<section id="over-mij" class="wp-block-group alignfull" style="border-top-color:var(--wp--preset--color--line);border-top-width:1px;padding-top:var(--wp--preset--spacing--60);padding-bottom:var(--wp--preset--spacing--60)">
	<!-- wp:columns {"verticalAlignment":"top"} -->
	<div class="wp-block-columns are-vertically-aligned-top">
		<!-- wp:column {"width":"35%"} -->
		<div class="wp-block-column" style="flex-basis:35%">
			<!-- wp:image {"sizeSlug":"medium","style":{"border":{"radius":"4px"}}} -->
			<figure class="wp-block-image size-medium has-custom-border"><img src="<?php echo esc_url( get_theme_file_uri( 'assets/foto-placeholder.svg' ) ); ?>" alt="[Voornaam] van Fluid Eight" style="border-radius:4px"/></figure>
			<!-- /wp:image -->
		</div>
		<!-- /wp:column -->
		<!-- wp:column {"width":"65%"} -->
		<div class="wp-block-column" style="flex-basis:65%">
			<!-- wp:heading -->
			<h2 class="wp-block-heading">Over mij</h2>
			<!-- /wp:heading -->
			<!-- wp:paragraph -->
			<p>[Twee of drie zinnen in je eigen woorden: wat je hiervoor deed, wat je aan kmo's bindt en waarom je dit werk graag doet. Schrijf het zoals je het aan een klant zou vertellen bij een koffie.]</p>
			<!-- /wp:paragraph -->
			<!-- wp:paragraph -->
			<p>Ik werk met een beperkt aantal klanten tegelijk. Je hebt dus altijd mij aan de lijn.</p>
			<!-- /wp:paragraph -->
		</div>
		<!-- /wp:column -->
	</div>
	<!-- /wp:columns -->
</section>
<!-- /wp:group -->
