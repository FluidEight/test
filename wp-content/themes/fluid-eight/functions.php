<?php
/**
 * Fluid Eight: thema-functies.
 *
 * Bewust klein gehouden. Alles wat met uiterlijk te maken heeft staat in theme.json.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

add_action( 'after_setup_theme', function () {
	add_theme_support( 'wp-block-styles' );
	add_editor_style( 'style.css' );
} );

add_action( 'wp_enqueue_scripts', function () {
	wp_enqueue_style( 'fluid-eight', get_stylesheet_uri(), array(), wp_get_theme()->get( 'Version' ) );
} );

// Lettertypes voorladen: voorkomt dat de kop eerst in Georgia verschijnt en dan verspringt.
add_action( 'wp_head', function () {
	$base = get_theme_file_uri( 'assets/fonts/' );
	foreach ( array( 'young-serif-latin-400-normal.woff2', 'schibsted-grotesk-latin-400-normal.woff2' ) as $font ) {
		printf( '<link rel="preload" href="%s" as="font" type="font/woff2" crossorigin>' . "\n", esc_url( $base . $font ) );
	}
}, 1 );

// Emoji-scripts van WordPress zijn overbodig: elk modern toestel toont emoji zelf.
remove_action( 'wp_head', 'print_emoji_detection_script', 7 );
remove_action( 'wp_print_styles', 'print_emoji_styles' );

// Blokstijlen die de patterns gebruiken. Zo kun je ze ook zelf kiezen in de editor.
add_action( 'init', function () {
	register_block_style( 'core/paragraph', array(
		'name'  => 'contact-direct',
		'label' => 'Contactgegevens (groot)',
	) );
	register_block_style( 'core/list', array(
		'name'  => 'stappen',
		'label' => 'Genummerde stappen',
	) );

	register_block_pattern_category( 'fluid-eight', array( 'label' => 'Fluid Eight' ) );
} );

// Favicon: de acht. Stel je later een eigen site-icoon in (Instellingen → Algemeen), dan wint dat.
add_action( 'wp_head', function () {
	if ( ! has_site_icon() ) {
		printf( '<link rel="icon" href="%s" type="image/svg+xml">' . "\n", esc_url( get_theme_file_uri( 'assets/favicon.svg' ) ) );
	}
} );
