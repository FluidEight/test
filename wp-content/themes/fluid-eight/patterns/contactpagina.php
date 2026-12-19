<?php
/**
 * Title: Contactpagina
 * Slug: fluid-eight/contactpagina
 * Categories: fluid-eight
 * Block Types: core/post-content
 * Post Types: page
 * Description: Formulier plus directe contactgegevens en wat er na je bericht gebeurt.
 */
?>
<!-- wp:paragraph {"fontSize":"large"} -->
<p class="has-large-font-size">Vertel kort wat je wil verbeteren. Ik antwoord [binnen twee werkdagen].</p>
<!-- /wp:paragraph -->

<!-- wp:columns {"style":{"spacing":{"margin":{"top":"var:preset|spacing|50"},"blockGap":{"left":"var:preset|spacing|60"}}}} -->
<div class="wp-block-columns" style="margin-top:var(--wp--preset--spacing--50)">
	<!-- wp:column {"width":"60%"} -->
	<div class="wp-block-column" style="flex-basis:60%">
		<!-- wp:heading {"level":2,"fontSize":"large"} --><h2 class="wp-block-heading has-large-font-size">Stuur een bericht</h2><!-- /wp:heading -->
		<!-- wp:paragraph {"backgroundColor":"wash","style":{"spacing":{"padding":{"top":"var:preset|spacing|40","bottom":"var:preset|spacing|40","left":"var:preset|spacing|40","right":"var:preset|spacing|40"}}}} -->
		<p class="has-wash-background-color has-background" style="padding-top:var(--wp--preset--spacing--40);padding-right:var(--wp--preset--spacing--40);padding-bottom:var(--wp--preset--spacing--40);padding-left:var(--wp--preset--spacing--40)">[Vervang dit blok door je contactformulier. Vraag enkel naam, e-mail, telefoon (optioneel) en je vraag. Zie README.]</p>
		<!-- /wp:paragraph -->
	</div>
	<!-- /wp:column -->

	<!-- wp:column {"width":"40%"} -->
	<div class="wp-block-column" style="flex-basis:40%">
		<!-- wp:heading {"level":2,"fontSize":"large"} --><h2 class="wp-block-heading has-large-font-size">Of rechtstreeks</h2><!-- /wp:heading -->
		<!-- wp:paragraph {"className":"is-style-contact-direct"} -->
		<p class="is-style-contact-direct"><a href="tel:+32470000000">0470 00 00 00</a><br><a href="mailto:hallo@fluideight.be">hallo@fluideight.be</a></p>
		<!-- /wp:paragraph -->

		<!-- wp:heading {"level":3,"style":{"spacing":{"margin":{"top":"var:preset|spacing|50"}}}} --><h3 class="wp-block-heading" style="margin-top:var(--wp--preset--spacing--50)">Wat er daarna gebeurt</h3><!-- /wp:heading -->
		<!-- wp:list {"ordered":true} -->
		<ol class="wp-block-list">
			<!-- wp:list-item --><li>Ik lees je bericht en stel een moment voor om te bellen.</li><!-- /wp:list-item -->
			<!-- wp:list-item --><li>We praten [een uur] over hoe je nu werkt. Dat gesprek is vrijblijvend.</li><!-- /wp:list-item -->
			<!-- wp:list-item --><li>Zie ik een kans, dan krijg je een voorstel met prijs.</li><!-- /wp:list-item -->
		</ol>
		<!-- /wp:list -->
	</div>
	<!-- /wp:column -->
</div>
<!-- /wp:columns -->
