package io.libdmmy.huk;

import android.app.Application;
import android.content.SharedPreferences;

public class Huk extends Application {
	SharedPreferences prefs;
	static Huk me;
	
	@Override
	public void onCreate() {
		me = this;
		super.onCreate();
		
		prefs = getSharedPreferences("prefs", MODE_PRIVATE);
	}
	
	public Huk get() {
		return me;
	}
}
